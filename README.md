# Rag-chatbot-aws

We are creating Rag based agentic chatbot to deploy on aws



\# ContextBot - RAG-Based AI Chatbot



ContextBot is an intelligent AI chatbot that combines Retrieval-Augmented Generation (RAG), semantic search and large language models to answer questions from documents. The application supports text and voice input and is containerized with Docker for AWS deployment.


## Live Demo

[Launch ContextBot AI Chatbot](https://hansen-planes-initiated-cleaner.trycloudflare.com)

The live demo is available while the AWS EC2 server and Cloudflare tunnel are running.


\## Features



\- Document-based question answering

\- Semantic search using vector embeddings

\- Voice input using Whisper

\- General AI chat and PDF upload

\- Password authentication

\- SQLite chat history

\- Docker containerization

\- AWS EC2 and ECR deployment



\## Architecture



```mermaid

flowchart TD

&#x20;   A\[PDF Documents] --> B\[Text Chunking]

&#x20;   B --> C\[Hugging Face Embeddings]

&#x20;   C --> D\[ChromaDB]

&#x20;   E\[User Question] --> F\[Chainlit]

&#x20;   F --> G\[Semantic Retrieval]

&#x20;   D --> G

&#x20;   G --> H\[Groq LLM]

&#x20;   H --> I\[AI Response]

```



\## Technology Stack



| Component | Technology |

|---|---|

| Programming | Python |

| Chat Interface | Chainlit |

| AI Framework | LangChain |

| LLM | GPT-OSS-20B via Groq |

| Embeddings | all-MiniLM-L6-v2 |

| Vector Database | ChromaDB |

| Speech Recognition | Whisper |

| Database | SQLite |

| Containerization | Docker |

| Cloud | AWS EC2 and ECR |



\## Run Locally



Clone the repository:



```bash

git clone https://github.com/Arpita-patil3104/ContextBot-RAG.git

cd ContextBot-RAG

pip install -r requirements-docker.txt

```



Create a `.env` file with your own credentials:



```env

GROQ\_API\_KEY=your\_api\_key

CHAINLIT\_AUTH\_SECRET=your\_generated\_secret

CHAT\_PASSWORD=your\_password

```



Initialize the application:



```bash

python init\_db.py

python ingest.py

chainlit run chatbot.py

```



Open http://localhost:8000



\## AWS Deployment



```mermaid

flowchart TD

&#x20;   A\[Source Code] --> B\[Docker Image]

&#x20;   B --> C\[AWS ECR]

&#x20;   C --> D\[AWS EC2]

&#x20;   D --> E\[Cloudflare HTTPS Tunnel]

&#x20;   E --> F\[User Browser]

```



\## Use Case



The chatbot uses a health insurance policy document as a

knowledge source to answer policy-related questions.



\## Project Credits



Adapted from the original Rag-chatbot-aws project:

https://github.com/saurumane/Rag-chatbot-aws



\## Application Preview



!\[ContextBot Interface](image.png)

