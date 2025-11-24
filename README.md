# Document Comparison API

A FastAPI application that uses Google's Gemini 2.5 Flash Lite (or compatible model) to compare two documents and highlight the differences.

## Features

-   **Document Comparison**: Accepts two text documents and returns a detailed list of differences.
-   **Gemini Integration**: Leverages the power of Gemini 2.5 Flash Lite for intelligent analysis.
-   **FastAPI**: Built on a modern, high-performance web framework.

## Prerequisites

-   Python 3.8+
-   A Google AI Studio API Key

## Installation

1.  **Clone the repository** (if applicable):
    ```bash
    git clone <repository-url>
    cd mika_project
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Copy the example environment file:
    ```bash
    cp .env.example .env
    ```

2.  Open `.env` and add your Google Gemini API key:
    ```env
    GEMINI_API_KEY=your_actual_api_key_here
    ```
    You can also configure the model name if needed:
    ```env
    GEMINI_MODEL_NAME=gemini-2.0-flash-lite-preview-02-05
    ```

## Usage

1.  **Start the server**:
    ```bash
    uvicorn main:app --reload
    ```

2.  **Compare Documents**:
    Send a POST request to `http://127.0.0.1:8000/compare` with the following JSON body:

    ```json
    {
      "doc1": "The quick brown fox jumps over the lazy dog.",
      "doc2": "The quick brown fox jumps over the sleeping dog."
    }
    ```

    **Example using curl**:
    ```bash
    curl -X POST "http://127.0.0.1:8000/compare" \
         -H "Content-Type: application/json" \
         -d '{"doc1": "The quick brown fox jumps over the lazy dog.", "doc2": "The quick brown fox jumps over the sleeping dog."}'
    ```

## License

[MIT](https://choosealicense.com/licenses/mit/)
