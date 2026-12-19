import io
import wave
from groq import AsyncGroq
from llm import ask
import secrets
import os
import chainlit as cl
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from chainlit.data.sql_alchemy import SQLAlchemyDataLayer
from langchain_community.document_loaders import PDFPlumberLoader

load_dotenv()
audio_client = AsyncGroq()

import json
import sqlite3

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-20b",
    temperature=0,
)

from rag import search_documents

# store list in db 

sqlite3.register_adapter(list,json.dumps)

#### Document reader ############# PDF

def pdf_reader(file_path):
    documents = PDFPlumberLoader(file_path).load()
    documents = [d for d in documents if not d.page_content.startswith("Contents")]
    return documents







# Save chats in database
@cl.data_layer
def get_data_layer():
    return SQLAlchemyDataLayer(conninfo="sqlite+aiosqlite:///chat_history.db")


# Left panel login
@cl.password_auth_callback
def auth_callback(username: str, password: str):

    saved_password = os.getenv("CHAT_PASSWORD")

    if username == "admin" and saved_password and secrets.compare_digest(
        password.encode(), saved_password.encode()
    ):
        return cl.User(
            identifier="admin",
            metadata={"role": "admin"}
        )

    return None


########## Dropdown code ###########
@cl.set_chat_profiles
async def chat_profiles():
    return[
        cl.ChatProfile(
            name = "Suraksha Health Policy Assistant",
            markdown_description = "Anwer Questions from the Suraksha Health Policy Document"
        ),
        cl.ChatProfile(
            name = "General Chat",
            markdown_description = "Ask Any general question it will answer"
        ),
    ]


def RAG_generate_answer(question):
    return ask(question)

def general_answer(question,document_text = None):
    if document_text:
        prompt = f"""
                You are a helpful Ai assistant , answer the user's question using this document context

                Document context : 
                {document_text}
                
                question : {question}
                """
        print(document_text)
    else:
        prompt = f"""
        You are a friendly and helpgul AI assistant.answer the user's question clearly and simply

        question : {question}
        """
    print(f"this is the prompt",prompt)
    print("this is text",document_text)
    response = llm.invoke(prompt)
    return response.content

@cl.on_chat_resume
async def resume(thread):
    pass


@cl.on_chat_start
async def start():
    profile = cl.user_session.get("chat_profile")
    if profile == "General Chat":
        await cl.Message(content="Hello!I am your general chat assistane, Ask me anything.").send()
    else:
        await cl.Message(content="Hello! I am your suraksha health Insurance chat assistane, Ask me anything about policy.").send()


@cl.on_message
async def main(message: cl.Message):
    question = message.content
    profile = cl.user_session.get("chat_profile")
    if profile == "General Chat":
        for file in message.elements:
            if file.name.lower().endswith('.pdf'):
                document_text = pdf_reader(file.path)
                print(document_text)
                cl.user_session.set("document_text",document_text)
                await cl.Message(content = f"I have read **{file.name}**.").send()
        document_text = cl.user_session.get("document_text")
        answer = general_answer(question,document_text)
    else:
        answer = RAG_generate_answer(question)
    await cl.Message(content=answer).send()

# Start microphone recording
@cl.on_audio_start
async def on_audio_start():
    cl.user_session.set("audio_buffer", bytearray())
    return True


# Collect audio chunks
@cl.on_audio_chunk
async def on_audio_chunk(chunk: cl.InputAudioChunk):
    buffer = cl.user_session.get("audio_buffer")

    if buffer is not None:
        buffer.extend(chunk.data)


# Convert recorded audio into text
@cl.on_audio_end
async def on_audio_end():
    buffer = cl.user_session.get("audio_buffer")
    cl.user_session.set("audio_buffer", None)

    if not buffer:
        await cl.Message(content="No audio recorded.").send()
        return

    try:
        audio_file = io.BytesIO()

        with wave.open(audio_file, "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(24000)
            wav.writeframes(bytes(buffer))

        # Speech to text
        transcription = await audio_client.audio.transcriptions.create(
            file=("audio.wav", audio_file.getvalue(), "audio/wav"),
            model="whisper-large-v3-turbo"
        )

        question = transcription.text.strip()

        if not question:
            await cl.Message(content="Please speak again.").send()
            return

                # Display voice question
        await cl.Message(
            content=f"🎤 You said: {question}"
        ).send()

        # Check selected chatbot
        profile = cl.user_session.get("chat_profile")

        # Generate AI answer
        if profile == "General Chat":
            document_text = cl.user_session.get("document_text")

            answer = await cl.make_async(general_answer)(
                question, document_text
            )
        else:
            answer = await cl.make_async(ask)(question)

        # Display AI answer
        await cl.Message(content=answer).send()
    except Exception as error:
        print("Audio error:", type(error).__name__)

        await cl.Message(
            content="Audio processing failed. Please try again."
        ).send()