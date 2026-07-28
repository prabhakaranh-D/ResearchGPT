# ResearchGPT System Architecture

## Frontend
Responsible for the user interface where users interact with the application.

## Backend
Processes requests, applies business logic, communicates with the database and AI services.

## PostgreSQL
Stores structured application data such as users, projects, chat history, and reports.

## Vector Database
Stores document embeddings for semantic search used by RAG.

## AI Layer
Responsible for planning, researching, summarizing, and generating reports.

## RAG Pipeline
Retrieves relevant information from uploaded documents before sending context to the AI model.

## File Storage
Stores uploaded documents such as PDFs, DOCX, and TXT files.