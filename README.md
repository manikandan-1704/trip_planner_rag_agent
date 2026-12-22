# Personal AI Travel Agent

An AI-powered travel planning backend built with **Python, Flask, LangChain, and Google Gemini**. The application acts as an intelligent travel assistant that helps users plan trips, answer destination-related questions, and get useful travel information through natural conversations.

## Key Features

### 1. AI-Powered Trip Planning
- Generate personalized travel itineraries based on destination, duration, travelers, and budget.
- Support trip modifications through follow-up conversations.
- Provide structured travel recommendations.

### 2. AI Agents and Tool Calling
- Uses LangChain agents with Google Gemini.
- Implements LLM-driven tool calling to execute backend functions based on user intent.
- Integrates specialized tools for budget calculation, travel knowledge retrieval, and weather information.
- Allows the AI agent to decide when external tools are needed to answer a question.
- Combines tool outputs with LLM reasoning to generate contextual responses.

### 3. Retrieval-Augmented Generation (RAG)
- Uses RAG to retrieve relevant travel knowledge.
- Stores document embeddings in a vector database.
- Uses Hugging Face embedding models for semantic search.
- Supplies retrieved context to Gemini for grounded responses.

### 4. Conversational Memory and Context Management
- Maintains conversation history across messages.
- Understands follow-up questions using previous conversation context.
- Manages pending trip requests when additional details are required.
- Supports conversational clarification for missing trip information.
- Distinguishes between new trip requests, trip updates, and general travel questions.

### 5. External API Integrations
- Weather API integration for destination-specific weather information.
- Travel information retrieval through RAG and available tools.
- Supports location-related questions, including distance and destination information where supported by integrations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | REST API framework |
| uv | Dependency and project management |
| LangChain | LLM integration and agent orchestration |
| Google Gemini | Large Language Model |
| Tool Calling | Dynamic backend function execution |
| RAG | Context-aware knowledge retrieval |
| Vector Database | Semantic document storage and retrieval |
| Hugging Face | Text embedding models |
| Weather API | Real-time weather information |

## Project Goals

This project explores practical implementation of:

- AI agents and tool calling.
- LLM integration and orchestration.
- Retrieval-Augmented Generation (RAG).
- Vector databases and semantic search.
- Hugging Face embeddings.
- Conversational memory and context management.
- Intent classification and conversational routing.
- External API integrations.
- Backend API development for AI applications.
