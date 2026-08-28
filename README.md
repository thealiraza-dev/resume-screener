# Resume Screening Tool

A lightweight, beginner‑friendly **Streamlit** application for screening resumes using Google Generative AI (Gemini).

## Project Structure
```
resume-screener/
├─ app.py                 # Streamlit entry point
├─ utils/
│  ├─ file_parser.py      # Parse PDF/DOCX files (placeholder)
│  ├─ gemini_analyzer.py  # Interface with Gemini API (placeholder)
│  └─ exporter.py         # Export analysis results (placeholder)
├─ requirements.txt       # Project dependencies
├─ .env.example           # Example environment variables
└─ README.md              # This file
```

## Setup
1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd resume-screener
   ```
2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   # source venv/bin/activate   # macOS/Linux
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables**
   - Copy `.env.example` to `.env` and add your Gemini API key:
     ```
     cp .env.example .env
     ```
   - Edit `.env` and replace `your_api_key_here` with your actual key.

## Running the App
```bash
streamlit run app.py
```
The UI will open in your default browser. Upload PDF or DOCX resumes to see placeholder parsing and analysis.

## Next Steps
- Implement real parsing logic in `utils/file_parser.py`.
- Add Gemini API calls in `utils/gemini_analyzer.py`.
- Expand export options in `utils/exporter.py` (CSV, JSON, etc.).
- Add unit tests and CI workflow.
