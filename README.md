# DocuTrust-Premium

**Enterprise-Grade Intelligent Document Analysis Platform using Advanced RAG**

DocuTrust-Premium is a full-stack AI-powered document intelligence platform built to help users upload documents, semantically search across them, and receive context-aware answers using a Retrieval-Augmented Generation (RAG) pipeline. The platform combines document parsing, chunking, embeddings, vector search, relevance grading, answer generation, verification, analytics, and an interactive premium frontend dashboard.

It is designed as a **major project / capstone project** focused on **AI-driven document understanding**, **semantic retrieval**, and **enterprise-style knowledge assistance**.

---

# Table of Contents

1. [Project Overview](#project-overview)
2. [Problem Statement](#problem-statement)
3. [Objectives](#objectives)
4. [Key Features](#key-features)
5. [System Architecture](#system-architecture)
6. [Project Workflow](#project-workflow)
7. [Technology Stack](#technology-stack)
8. [Folder Structure](#folder-structure)
9. [Backend Module Description](#backend-module-description)
10. [Frontend Module Description](#frontend-module-description)
11. [Database Design](#database-design)
12. [RAG Pipeline Explanation](#rag-pipeline-explanation)
13. [API Endpoints](#api-endpoints)
14. [How to Run the Project](#how-to-run-the-project)
15. [Installation Steps](#installation-steps)
16. [Sample User Flow](#sample-user-flow)
17. [Screens / UI Modules](#screens--ui-modules)
18. [Advantages of the System](#advantages-of-the-system)
19. [Limitations](#limitations)
20. [Future Enhancements](#future-enhancements)
21. [Conclusion](#conclusion)

---

# Project Overview

**DocuTrust-Premium** is a smart document research and analysis platform that allows users to:

* upload documents such as PDFs and text-based files,
* process them into smaller semantic chunks,
* convert chunks into vector embeddings,
* store them in a vector database,
* retrieve the most relevant information for a user’s query,
* generate an answer from retrieved context,
* provide analytics and document insights in a premium dashboard interface.

The project focuses on creating a **document-centric AI assistant** that can reduce the effort required to manually search large files, reports, notes, guides, and policy documents.

This platform is especially useful in domains such as:

* academic research
* enterprise knowledge management
* internal policy assistance
* digital archive search
* educational content exploration
* report summarization and Q&A

---

# Problem Statement

Traditional document search systems are limited because they usually rely on simple keyword matching and fail to understand the meaning of user queries. When the number of documents increases, it becomes difficult for users to manually browse and locate exact answers. At the same time, generic AI chat systems may produce unsupported answers if they are not grounded in the uploaded document content.

The main problems addressed by this project are:

* difficulty in extracting useful information from long documents,
* lack of semantic search in traditional portals,
* slow manual document review,
* poor retrieval quality in keyword-only systems,
* inability to verify whether the generated answer actually matches the document context,
* absence of a unified platform for upload, search, query answering, and analytics.

DocuTrust-Premium solves these issues by combining **document processing + vector retrieval + relevance grading + AI answer generation** into one system.

---

# Objectives

The main objectives of DocuTrust-Premium are:

1. **To build an intelligent document analysis platform** capable of processing and querying uploaded documents.
2. **To implement a Retrieval-Augmented Generation (RAG) workflow** for grounded question answering.
3. **To perform semantic search** using embeddings and a vector database rather than relying only on keywords.
4. **To improve answer quality** using relevance grading and verification steps.
5. **To provide a premium and user-friendly dashboard** for document upload, querying, and analytics.
6. **To store document metadata, chunks, and query history** for future analysis.
7. **To demonstrate a practical full-stack AI major project** using Python, Flask, vector search, and modern frontend design.

---

# Key Features

## 1) Document Upload and Processing

* Upload supported documents to the system
* Securely store uploaded files on the backend
* Extract text content from documents
* Generate metadata such as file name, size, and type

## 2) Automatic Chunking

* Large documents are split into smaller chunks
* Chunks preserve meaningful context for better retrieval
* Chunk metadata is stored for traceability

## 3) Embedding-Based Semantic Search

* Each document chunk is converted into vector embeddings
* Embeddings are stored in **ChromaDB**
* User queries are also processed semantically to find the most relevant chunks

## 4) Advanced RAG Pipeline

* Query rewriting for better retrieval
* Multi-step retrieval across the vector database
* Relevance grading for filtering results
* Answer generation from retrieved contexts
* Verification of final response quality

## 5) Premium Frontend Dashboard

* modern UI/UX
* responsive dashboard layout
* document panel, query panel, analytics panel
* clean navigation and premium interface design

## 6) Query and Analysis History

* store analysis records
* save question, response, context, confidence, and processing time
* enable tracking of user interactions

## 7) Analytics View

* total documents processed
* total queries performed
* response metrics and usage stats
* visual dashboard sections

## 8) Session Support

* create and update user sessions
* track session-based interactions

---

# System Architecture

DocuTrust-Premium follows a **full-stack AI application architecture**.

## High-Level Layers

### 1. Frontend Layer

The frontend provides the user interface for:

* landing page
* workspace dashboard
* document upload
* query submission
* result display
* analytics view

### 2. API Layer

The Flask backend exposes REST endpoints for:

* health checks
* document upload
* document listing
* document deletion
* query execution
* session management
* analytics and history access

### 3. RAG / AI Layer

This layer performs:

* document processing
* chunk generation
* embedding creation
* semantic retrieval
* relevance grading
* answer generation
* verification

### 4. Storage Layer

Two types of storage are used:

#### Relational Storage

SQLite + SQLAlchemy store:

* document records
* document chunks
* analysis history
* session data

#### Vector Storage

ChromaDB stores:

* vector embeddings of chunks
* metadata required for semantic retrieval

---

# Project Workflow

The overall working of the project is as follows:

## Step 1: User uploads a document

The user opens the workspace and uploads a supported document such as a PDF.

## Step 2: Backend stores the file

The backend saves the file inside the upload folder and records metadata such as:

* filename
* file type
* file size
* hash
* upload timestamp

## Step 3: Document processing begins

The RAG pipeline processes the document:

* text extraction
* segmentation
* chunking
* metadata creation

## Step 4: Embeddings are generated

Each chunk is converted into a vector representation using the embedding module.

## Step 5: Chunks are indexed in ChromaDB

The vectors and metadata are stored in the vector collection.

## Step 6: User submits a question

The user enters a natural language query in the query panel.

## Step 7: Query rewriting and retrieval

The query is rewritten / expanded if needed, then the system retrieves relevant chunks from the vector database.

## Step 8: Relevance grading

Retrieved chunks are scored for relevance so that only useful context is passed to the answer generator.

## Step 9: Answer generation

The answer agent generates a response using the retrieved context.

## Step 10: Verification and scoring

The system checks confidence / verification signals and stores the analysis result.

## Step 11: Result shown in frontend

The answer, context, and analytics are displayed in the premium workspace.

---

# Technology Stack

## Backend

* **Python**
* **Flask**
* **Flask-SocketIO**
* **SQLAlchemy**
* **SQLite**
* **ChromaDB**
* **Werkzeug**
* **dotenv / environment configuration**
* AI / embedding / retrieval utilities used inside the RAG pipeline

## Frontend

* **HTML5**
* **CSS3**
* **JavaScript**
* **Font Awesome**
* premium dashboard styling
* multi-view workspace interface

## AI / RAG Components

* document processing
* chunking
* embeddings generation
* vector retrieval
* relevance grading
* hallucination / verification support
* query rewriting
* answer generation agents

---

# Folder Structure

```bash
DocuTrust-Premium/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── models.py
│   │   ├── database.py
│   │   ├── rag/
│   │   │   ├── __init__.py
│   │   │   ├── rag_pipeline.py
│   │   │   ├── document_processor.py
│   │   │   ├── embeddings.py
│   │   │   ├── graders.py
│   │   │   ├── query_rewriter.py
│   │   │   ├── groq_client.py
│   │   │   └── agents.py
│   │   └── api/
│   │       ├── __init__.py
│   │       ├── routes.py
│   │       └── websocket.py
│   ├── requirements.txt
│   ├── setup_groq.py
│   ├── .env
│   ├── uploads/
│   ├── instance/
│   └── chroma_db/
│
├── frontend/
│   ├── index.html
│   ├── workspace.html
│   ├── style.css
│   ├── workspace.css
│   ├── script.js
│   ├── workspace.js
│   ├── 3d/
│   └── assets/
│
├── start.py
├── start.sh
├── start.bat
└── README.md
```

---

# Backend Module Description

## 1) `backend/app/main.py`

This is the main application entry point.

### Responsibilities

* create the Flask app
* initialize the backend application
* serve frontend files
* expose the root route
* start the application using SocketIO support

---

## 2) `backend/app/config.py`

Contains project configuration values such as:

* upload folder path
* allowed file extensions
* debug settings
* database configuration
* vector store configuration
* top-k retrieval settings
* other global constants

---

## 3) `backend/app/database.py`

Handles database initialization and SQLAlchemy setup.

### Responsibilities

* create DB instance
* connect Flask app to database
* initialize tables and DB bindings

---

## 4) `backend/app/models.py`

Defines the data models used by the platform.

Likely core models include:

* **Document**
* **DocumentChunk**
* **Analysis**
* **Session**

### Model purposes

#### Document

Stores uploaded file metadata:

* filename
* file path
* file type
* file size
* content hash
* processing status
* timestamps

#### DocumentChunk

Stores processed chunks:

* document id
* chunk index
* chunk content
* chunk metadata
* embedding reference id (if mapped)

#### Analysis

Stores query execution history:

* query text
* generated answer
* context used
* confidence score
* processing time

#### Session

Stores session-related data for user interaction tracking.

---

## 5) `backend/app/api/routes.py`

Contains the REST API routes for the application.

### Main responsibilities

* document upload API
* list documents API
* get document details API
* delete document API
* query documents API
* session creation and update
* analyses / analytics endpoints
* health check endpoint

This is one of the most important files in the backend because it acts as the bridge between the frontend and the RAG system.

---

## 6) `backend/app/api/websocket.py`

Used for WebSocket communication.
This can be extended for:

* live progress updates during document processing
* real-time query feedback
* analytics streaming
* status notifications

---

# RAG Module Description

The `backend/app/rag/` folder contains the AI core of the system.

---

## 1) `rag_pipeline.py`

This is the **central orchestrator** of the entire RAG workflow.

### Main responsibilities

* initialize all RAG components
* initialize ChromaDB vector collection
* process documents
* generate embeddings
* retrieve chunks
* rank results
* call graders
* generate final answer
* return structured output

### Pipeline stages

1. document processing
2. chunk generation
3. embeddings creation
4. vector store insertion
5. query rewriting
6. retrieval
7. deduplication
8. ranking
9. relevance grading
10. answer generation
11. verification

---

## 2) `document_processor.py`

Responsible for converting raw uploaded files into machine-usable textual chunks.

### Main tasks

* open and parse supported files
* extract text content
* normalize text
* split text into chunks
* attach metadata such as page/chunk info

---

## 3) `embeddings.py`

Responsible for generating vector embeddings from document chunks and/or user queries.

### Purpose

* convert text into numerical vector representations
* support semantic similarity search in ChromaDB

---

## 4) `graders.py`

Contains grading logic for retrieved content.

### Possible responsibilities

* relevance scoring of retrieved chunks
* hallucination / confidence scoring
* filtering low-quality retrieval results

This helps improve answer quality and reduces irrelevant contexts.

---

## 5) `query_rewriter.py`

Improves the user query before retrieval.

### Why it matters

Users often ask short, ambiguous, or incomplete questions.
This module can:

* expand the query
* rephrase it
* generate alternate versions
* improve retrieval recall

---

## 6) `agents.py`

Contains higher-level AI agents used in the pipeline.

Based on the project structure, the pipeline uses:

* **ResearchAgent**
* **AnswerAgent**
* **VerificationAgent**

### Their roles

#### ResearchAgent

focuses on collecting or organizing relevant context.

#### AnswerAgent

uses the retrieved context to produce a natural language answer.

#### VerificationAgent

checks if the final answer is consistent with retrieved evidence and may return confidence signals.

---

## 7) `groq_client.py`

This file suggests integration with a model provider / inference service.
It can be used to connect the project with external LLM-based generation or acceleration.

---

# Frontend Module Description

The frontend is divided into a landing page and a workspace page.

---

# 1) `frontend/index.html`

This is the landing page of the platform.

### Purpose

* introduce the product
* highlight major features
* show premium branding
* provide a call-to-action to launch the workspace

### Likely sections

* navigation bar
* hero section
* product highlights
* feature cards
* call-to-action buttons
* premium visual elements

---

# 2) `frontend/workspace.html`

This is the main working interface of the application.

### Main modules visible in workspace

* Dashboard view
* Documents view
* Query view
* Analytics view

### Workspace features

* upload document modal
* document listing panel
* query submission panel
* result display section
* analytics cards and charts area

---

# 3) `frontend/style.css`

Contains styling for the landing page:

* theme colors
* hero layout
* buttons
* navigation
* animations
* cards
* typography
* responsive design

---

# 4) `frontend/workspace.css`

Contains the dashboard / application styling:

* workspace navigation
* stats cards
* document panels
* query cards
* analytics layout
* glassmorphism effects
* responsiveness

---

# 5) `frontend/script.js`

JavaScript for the landing page.

### Possible functions

* navigation behavior
* modal interactions
* smooth scrolling
* button actions
* hero / UI interactions
* reveal animations

---

# 6) `frontend/workspace.js`

This is the main frontend logic for the application workspace.

### Key frontend responsibilities

* switch between dashboard / documents / query / analytics views
* open upload modal
* handle file upload request
* submit user query to backend
* render query results
* fetch dashboard stats
* fetch document list
* fetch analytics
* refresh views dynamically

---

# Database Design

DocuTrust-Premium uses **SQLite with SQLAlchemy** for structured application data.

## Main Entities

---

## 1) Document Table

Stores uploaded document details.

### Suggested fields

* `id`
* `filename`
* `file_path`
* `file_type`
* `file_size`
* `content_hash`
* `status`
* `created_at`

---

## 2) DocumentChunk Table

Stores processed chunks of a document.

### Suggested fields

* `id`
* `document_id`
* `chunk_index`
* `content`
* `chunk_metadata`
* `embedding_id`

---

## 3) Analysis Table

Stores query-answer history and performance metrics.

### Suggested fields

* `id`
* `document_id`
* `query`
* `response`
* `context`
* `confidence_score`
* `processing_time`
* `created_at`

---

## 4) Session Table

Stores session information.

### Suggested fields

* `id`
* `session_id`
* `data`
* `created_at`
* `updated_at`

---

# RAG Pipeline Explanation

The RAG pipeline is the heart of the project.

## Input

* uploaded documents
* user question

## Output

* generated answer
* relevant context chunks
* verification/confidence info
* processing metrics

## Internal RAG Flow

### Stage 1: Document Ingestion

The document is uploaded and saved to the server.

### Stage 2: Text Extraction

The document processor extracts text from the uploaded file.

### Stage 3: Chunking

The text is split into smaller units to make retrieval more accurate.

### Stage 4: Embedding Generation

Each chunk is transformed into a semantic vector representation.

### Stage 5: Vector Storage

Vectors are stored in ChromaDB for fast similarity search.

### Stage 6: Query Rewriting

The input question is rewritten into one or more improved search queries.

### Stage 7: Retrieval

The system searches ChromaDB for the top relevant chunks.

### Stage 8: Ranking & Deduplication

Results are deduplicated and ranked.

### Stage 9: Relevance Grading

Each retrieved chunk is graded to keep only useful evidence.

### Stage 10: Answer Generation

The answer agent generates a final response using the selected context.

### Stage 11: Verification

The verification component estimates whether the answer is grounded and useful.

---

# API Endpoints

Below is the logical API structure based on the current backend.

## Health

### `GET /api/health`

Returns backend health status.

---

## Documents

### `GET /api/documents`

Returns list of uploaded documents.

### `POST /api/documents/upload`

Uploads and processes a new document.

### `GET /api/documents/<doc_id>`

Returns a single document with chunk details.

### `DELETE /api/documents/<doc_id>`

Deletes a document and associated records.

---

## Query

### `POST /api/query`

Accepts a user question and returns:

* answer
* contexts
* verification details
* hallucination / confidence signals
* processing time

---

## Sessions

### `POST /api/sessions`

Creates a new session.

### `GET /api/sessions/<session_id>`

Returns session data.

### `PUT /api/sessions/<session_id>`

Updates session information.

---

## Analyses / History

### `GET /api/analyses`

Returns stored analysis records and/or analytics information.

---

# How to Run the Project

There are multiple ways to run the project.

---

# Method 1: Using `start.py`

From the project root:

```bash
python start.py
```

This launcher:

* checks environment configuration,
* creates a virtual environment if required,
* installs dependencies,
* sets backend Python path,
* runs the Flask app.

---

# Method 2: Run Backend Manually

## Step 1: Move to backend

```bash
cd backend
```

## Step 2: Create virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Configure environment variables

Create or update the `.env` file in the `backend/` folder.

Example:

```env
OPENAI_API_KEY=your_api_key_here
SECRET_KEY=your_secret_key_here
FLASK_ENV=development
```

> If your project is using Groq or any other model provider, add those keys too based on your implementation.

## Step 5: Run the backend

From the project root or backend environment:

```bash
python -m app.main
```

or run through the launcher:

```bash
python start.py
```

---

# Installation Steps

## 1. Clone or extract the project

```bash
git clone <repository-url>
cd DocuTrust-Premium
```

## 2. Create virtual environment

```bash
python -m venv backend/venv
```

## 3. Activate virtual environment

### Windows

```bash
backend\venv\Scripts\activate
```

### Linux/macOS

```bash
source backend/venv/bin/activate
```

## 4. Install required packages

```bash
pip install -r backend/requirements.txt
```

## 5. Set environment variables in `backend/.env`

## 6. Run the project

```bash
python start.py
```

## 7. Open the application

Open:

```text
http://localhost:5000
```

---

# Sample User Flow

## Scenario: Upload and Query a PDF

### Step 1

Open the landing page and click **Launch App**.

### Step 2

Go to the workspace and upload a document such as:

* report PDF
* notes
* policy file
* guide

### Step 3

The backend processes the file and creates vector embeddings.

### Step 4

Switch to the query section and ask a question like:

* “What are the main findings in this report?”
* “Summarize the key recommendations.”
* “What does the document say about digital connectivity?”

### Step 5

The system retrieves relevant chunks and generates a response.

### Step 6

The answer is shown along with processing and confidence-related information.

---

# Screens / UI Modules

The frontend is organized into the following user-facing modules:

## 1) Landing Page

* hero banner
* navigation
* feature cards
* launch CTA

## 2) Dashboard

* overview cards
* quick stats
* recent document / usage insights

## 3) Documents View

* upload modal
* document listing
* file status

## 4) Query View

* text input for natural language questions
* answer display panel
* query history / response rendering

## 5) Analytics View

* analysis metrics
* system insights
* usage visualization

---

# Advantages of the System

* improves document search efficiency
* provides semantic rather than keyword-only retrieval
* reduces manual effort in reading long documents
* stores interaction history for analysis
* supports modular AI architecture
* can be extended to enterprise knowledge systems
* combines backend AI logic with premium user experience

---

# Limitations

Although the project is powerful, some limitations may still exist depending on the current implementation:

1. answer quality depends on the uploaded document quality
2. unsupported or scanned image PDFs may require OCR support
3. model/API-based generation may require internet or API credentials
4. vector retrieval quality depends on chunking strategy and embedding model
5. current deployment may be local / single-user unless extended for multi-user production use

---

# Future Enhancements

DocuTrust-Premium can be extended in many ways:

## AI / RAG Enhancements

* add OCR for scanned PDFs
* use advanced rerankers / cross-encoders
* multi-document citation-based answer generation
* source highlighting in the answer
* CRAG / self-corrective loops with web fallback
* agent memory and conversation continuity
* hybrid retrieval (BM25 + vector search)

## Product / System Enhancements

* user authentication and role-based access
* MongoDB / PostgreSQL for production-scale storage
* cloud deployment
* document sharing and collaboration
* export answers to PDF / DOCX
* admin dashboard
* fine-grained analytics and usage reporting

## Frontend Enhancements

* drag-and-drop document management
* charts and graphs for analytics
* real-time WebSocket progress indicators
* better mobile responsiveness
* dark/light mode
* source citation UI cards

---

# Conclusion

DocuTrust-Premium is a strong full-stack AI major project that demonstrates how modern document intelligence systems can be built using **Flask, SQLAlchemy, vector databases, embeddings, semantic retrieval, and premium frontend design**.

The project goes beyond a simple upload-and-search portal by introducing a structured **RAG workflow** that processes documents, indexes semantic chunks, retrieves relevant evidence, and generates useful answers for the user. It also includes a polished workspace interface, history management, analytics support, and modular backend architecture, making it a solid foundation for both academic submission and future real-world expansion.

In short, DocuTrust-Premium is an **AI-powered document analysis and research platform** designed to make document understanding faster, smarter, and more interactive.

---

# Suggested Credits / Author Section

## Developed By

Y BHARGAVI

## Project Title

**DocuTrust-Premium: Enterprise Intelligent Document Analysis using Advanced RAG**

## Academic Purpose

Major Project 

## Guide / Institution

Sri Venkateswara College Of Engineering & Technology(Autonomous), Chittoor, AP
