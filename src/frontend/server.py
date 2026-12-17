from pathlib import Path
import shutil
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = (BASE_DIR / "backend" / "data").resolve()


@app.get("/")
async def serve_frontend():
    return FileResponse(BASE_DIR / "frontend" / "index.html")


@app.post("/upload")
def upload_files(files: list[UploadFile] = File(...)):
    saved, skipped = [], []
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    for file in files:
        if not file.filename:
            skipped.append("")
            continue

        safe_rel_path = Path(file.filename.lstrip("/\\"))
        dest = (UPLOAD_DIR / safe_rel_path).resolve()

        # Reject anything that escapes UPLOAD_DIR (e.g. via "..")
        if not dest.is_relative_to(UPLOAD_DIR) or dest == UPLOAD_DIR:
            skipped.append(file.filename)
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)

        with dest.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        saved.append(str(safe_rel_path))

    return {"uploaded_count": len(saved), "files": saved, "skipped": skipped}