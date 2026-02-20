from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from github_utils import get_repo_files, get_file_content
from ai_analyzer import analyze_code

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

VALID_EXTENSIONS = [".py", ".js", ".cpp", ".java"]

@app.get("/")
def home():
    return {"message": "AI GitHub Reviewer is running 🚀"}

@app.post("/analyze")
def analyze_repo(data: dict):
    repo = data.get("repo")

    files = get_repo_files(repo)
    all_analysis = []

    for file in files:
        if file["type"] == "file":
            if any(file["name"].endswith(ext) for ext in VALID_EXTENSIONS):

                code = get_file_content(file["url"])

                if code.strip():
                    prompt = f"""
                    Analyze this code and provide:
                    - Bugs
                    - Improvements
                    - Code Quality Feedback

                    CODE:
                    {code}
                    """

                    analysis = analyze_code(prompt)
                    all_analysis.append(analysis)

    final_prompt = f"""
    Combine the following analyses into a final structured report:

    {all_analysis}

    OUTPUT FORMAT:
    - Overall Score (out of 10)
    - Key Bugs
    - Major Improvements
    - Code Quality Feedback
    - Final Summary
    """

    final_report = analyze_code(final_prompt)

    return {"final_report": final_report}