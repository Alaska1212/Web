from fastapi import FastAPI, UploadFile, File

app = FastAPI()


@app.get("/")
def root():
    return {"message": "FastAPI працює"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8")

    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    sentences = [s for s in text.replace("\n", " ").split(".") if s.strip()]
    words = [w for w in text.split() if w.strip()]

    return {
        "filename": file.filename,
        "paragraphs": len(paragraphs),
        "sentences": len(sentences),
        "words": len(words),
    }
