from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Enterprise PromptOps Explorer", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.middleware("http")
async def fresh_session_responses(request: Request, call_next):
    """Keep this research portal stateless and prevent stale browser assets."""
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    response.headers["Clear-Site-Data"] = '"cache", "cookies", "storage"'
    return response

PAGES = {
    "dashboard": {"title": "Dashboard", "subtitle": "A practical map of enterprise PromptOps"},
    "enterprise": {"title": "Custom Enterprise Layer", "subtitle": "Governance controls above the PromptOps platform"},
    "phoenix": {"title": "Arize Phoenix Explorer", "subtitle": "Educational explorer — not the Phoenix product UI"},
    "langfuse": {"title": "Langfuse Explorer", "subtitle": "Educational explorer — not the Langfuse product UI"},
    "features": {"title": "Feature Comparison", "subtitle": "Capability comparison with enterprise context"},
    "architectures": {"title": "Architecture Comparison", "subtitle": "Four viable operating models"},
    "recommended": {"title": "Recommended Architecture", "subtitle": "Choose by operating context, not a universal winner"},
    "recommendation": {"title": "Our Recommendation", "subtitle": "A balanced conclusion for enterprise decision makers"},
    "documentation": {"title": "Documentation", "subtitle": "Operating guidance, practices, and official sources"},
}

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(request, "page.html", {"page": "dashboard", **PAGES["dashboard"]})

@app.get("/health")
async def health():
    return {"status": "ok", "application": "Enterprise PromptOps Explorer"}

@app.get("/roadmap", include_in_schema=False)
async def legacy_roadmap():
    """Redirect the former standalone roadmap to the integrated enterprise layer."""
    return RedirectResponse(url="/enterprise", status_code=307)

@app.get("/{page}", response_class=HTMLResponse)
async def page(request: Request, page: str):
    data = PAGES.get(page)
    if not data:
        return HTMLResponse("Not found", status_code=404)
    return templates.TemplateResponse(request, "page.html", {"page": page, **data})
