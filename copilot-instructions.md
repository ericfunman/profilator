# Profilator Project Setup Instructions

## 1. Project Requirements
- Python 3.8+
- pip
- YouTube Data API v3 key (free)

## 2. Scaffold the Project
- Project structure created:
  - `profilator/` (main package with Streamlit app)
  - `profilator/main.py` (YouTube comment extractor - OpenAI integration temporarily removed)
  - `requirements.txt` (dependencies: streamlit, google-api-python-client)
  - `tests/` (unit tests)
  - `README.md` (documentation)
  - `.env` (YouTube API key template)
  - `.gitignore` (ignore sensitive files and generated comment files)

## 3. Configure API Key
- Get YouTube API key from Google Cloud Console
- Update `.env` file with your YouTube API key

## 4. Install Dependencies
- All dependencies installed: streamlit, google-api-python-client

## 5. Run the Application
```bash
streamlit run profilator/main.py
```

## 6. Test the Functionality
- Enter search term (e.g., "robot tondeuse")
- Click "Extraire les commentaires"
- Wait for video search and comment extraction
- Download the generated comment file

---
The Profilator application is now ready for YouTube comment extraction!