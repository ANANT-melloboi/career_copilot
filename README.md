# AI Career Co-Pilot

A powerful multi-agent system designed using ADK + Gemini + MCP + A2A protocol for resume review, job matching, and interview simulation.

## Features

- **Resume Review Agent**: Analyzes resumes and provides detailed feedback on structure, content, and ATS compatibility
- **Job Matching Agent**: Searches for relevant job opportunities based on candidate profiles
- **Interview Simulation Agent**: Generates interview questions and evaluates candidate responses
- **A2A Protocol**: Structured communication protocol between agents
- **Session & Memory Management**: Personalized experience with user session tracking
- **Observability**: Comprehensive logging, tracing, and metrics collection

## Architecture

The system follows a multi-agent architecture where each agent has a specific responsibility:

```mermaid
graph TD
    A[User Interface] --> B[Resume Review Agent]
    A --> C[Job Matching Agent]
    A --> D[Interview Simulation Agent]
    B --> E[A2A Protocol]
    C --> E
    D --> E
    E --> F[Memory Manager]
    E --> G[Observability System]
```

## Installation

1. Clone the repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Get a Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

## Usage

1. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
2. Enter your Gemini API key in the sidebar
3. Use the different tabs to access various features:
   - **Resume Review**: Analyze and improve your resume
   - **Job Matching**: Find relevant job opportunities
   - **Interview Practice**: Generate and practice interview questions
   - **Analytics**: View system metrics and session data

## Components

### Agents
- `agents.py`: Implementation of all agents (ResumeReviewAgent, JobMatchingAgent, InterviewSimulatorAgent)

### A2A Protocol
- `a2a_protocol.py`: Agent-to-Agent communication protocol for structured message passing

### Memory Management
- `memory.py`: Session and persistent memory management for personalized experiences

### Observability
- `observability.py`: Logging, tracing, and metrics collection system

### User Interface
- `app.py`: Streamlit-based user interface

## Requirements

- Python 3.8+
- Streamlit 1.31.0
- Google Generative AI 0.3.1

## Deployment

The system can be deployed to Vertex AI Agent Engine as required for Day 5 of the course.

## License

This project is licensed under the MIT License.