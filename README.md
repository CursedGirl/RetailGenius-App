# 🛍️ RetailGenius AI

**RetailGenius AI** is an intelligent marketing assistant designed for small retailers. It helps shop owners generate high-quality, omnichannel marketing content from a single product photo using the power of **Google Gemini 2.0 Flash**.

## ✨ Features

-   **📸 Content Generator**: Upload a photo and get:
    -   Instagram/Facebook posts (Caption + Hashtags).
    -   TikTok/Reels scripts (Visuals + Audio).
-   **🗓️ Omnichannel Campaign Planner**: Define a goal (e.g., "Black Friday") and get a full 3-phase strategy (Teaser, Launch, Urgency) covering Feed, Stories, Email, and Ads.
-   **⭐ Review Manager**: Analyze customer reviews and generate professional, empathetic responses in multiple languages.
-   **🕵️ Viral Analyzer ("El Espía")**: Reverse-engineer competitor posts to understand their success formula.

## 🚀 Tech Stack

-   **Python 3.10+**
-   **Streamlit**: For the frontend UI.
-   **Google Gemini API (google-genai)**: For multimodal AI generation.
-   **Pillow (PIL)**: For image processing.

## 🛠️ Setup & Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/retailgenius-ai.git
    cd retailgenius-ai
    ```

2.  Create a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4.  Set up environment variables:
    -   Create a `.env` file (or use Streamlit secrets).
    -   Add your API Key: `GOOGLE_API_KEY=your_key_here`.

5.  Run the app:
    ```bash
    streamlit run app.py
    ```

## 📄 License
MIT License.
