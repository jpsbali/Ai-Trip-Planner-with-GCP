# Installation Guide - AI Travel Itinerary Planner

This guide provides step-by-step instructions to set up and run the AI Travel Itinerary Planner locally on your machine.

## Prerequisites

Ensure you have the following installed:
- **Python 3.10+**: [Download Python](https://www.python.org/downloads/)
- **Git**: [Download Git](https://git-scm.com/downloads)

You will also need API keys for the following services:
- **Groq API Key**: For the LLM inference (Get Key)
- **Tavily API Key**: For AI search capabilities (Get Key)
- **Serper API Key**: For Google search results (Get Key)

## Local Setup

### 1. Clone the Repository

Open your terminal and run:

```bash
git clone <repository-url>
cd Ai-Trip-Planner-with-GCP
```

### 2. Create a Virtual Environment

It is highly recommended to use a virtual environment to isolate dependencies.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a file named `.env` in the root directory of the project. Add your API keys to this file:

```ini
GROQ_API_KEY="your_groq_api_key_here"
TAVILY_API_KEY="your_tavily_api_key_here"
SERPER_API_KEY="your_serper_api_key_here"
```

### 5. Run the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The application should automatically open in your default web browser at `http://localhost:8501`.


## Docker Setup

Alternatively, you can run the application using Docker.

### 1. Build the Image

```bash
docker build -t travel-planner .
```

### 2. Run the Container

Make sure your `.env` file is configured (as per step 4 above), then run:

```bash
docker run -p 8501:8501 --env-file .env travel-planner
```

Access the app at `http://localhost:8501`.