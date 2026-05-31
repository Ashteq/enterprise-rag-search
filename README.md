# Enterprise RAG Search

A production-ready Retrieval-Augmented Generation (RAG) system for enterprise document search and Q&A.

## Project Structure

\enterprise-rag-search/
├── app/                    # Application code
│   ├── api/               # FastAPI routes and endpoints
│   ├── core/              # Configuration and settings
│   ├── db/                # Database connection and queries
│   ├── models/            # SQLAlchemy ORM models
│   └── services/          # Business logic (parsing, embedding, retrieval)
├── data/
│   ├── raw/               # Uploaded PDFs and source documents
│   └── processed/         # Cleaned and chunked data
├── tests/                 # Unit and integration tests
├── docker/                # Docker configurations
├── scripts/               # Utility scripts
├── notebooks/             # Jupyter notebooks for evaluation (Ragas)
├── .github/workflows/     # CI/CD pipelines
├── main.py                # Entry point
├── docker-compose.yml     # Docker Compose configuration
├── Dockerfile             # Docker image definition
└── requirements.txt       # Python dependencies
\
## Quick Start

### Prerequisites
- Python 3.10+
- Docker and Docker Compose

### Local Development

1. Create virtual environment:
   \\ash
   python -m venv venv
   source venv/bin/activate
   \
2. Install dependencies:
   \\ash
   pip install -r requirements.txt
   \
3. Run the application:
   \\ash
   python main.py
   \
### Using Docker

\\ash
docker-compose up
\
The API will be available at \http://localhost:8000
## License

MIT
