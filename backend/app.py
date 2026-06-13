from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

from models import AssistantRequest, AssistantResponse, ErrorResponse
from openrouter_client import OpenRouterError, generate_answer


app = FastAPI(title="Neuro Helper")


@app.get("/healthz", response_class=PlainTextResponse)
def healthz() -> str:
    return "ok"


@app.post(
    "/api/assistant",
    response_model=AssistantResponse,
    responses={500: {"model": ErrorResponse}},
)
def assistant(request: AssistantRequest) -> AssistantResponse | JSONResponse:
    try:
        answer = generate_answer(request.query, request.mode)
    except OpenRouterError as exc:
        return JSONResponse(status_code=500, content={"error": str(exc)})
    return AssistantResponse(answer=answer)


frontend_dist = Path(__file__).resolve().parent / "frontend_dist"
if frontend_dist.exists():
    assets_dir = frontend_dist / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/{path:path}", include_in_schema=False)
    def serve_spa(path: str) -> FileResponse:
        requested_path = frontend_dist / path
        if path and requested_path.is_file():
            return FileResponse(requested_path)
        return FileResponse(frontend_dist / "index.html")
