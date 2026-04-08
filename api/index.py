from psychology_quest.main import main, PACKS, _PACKS_DIR
from engine.web.hub import create_hub_app
from engine.skill_pack import load_skill_pack

packs = [load_skill_pack(name, packs_dir=_PACKS_DIR) for name in PACKS]
app = create_hub_app(packs) if packs else None

if app is None:
    from starlette.applications import Starlette
    from starlette.responses import HTMLResponse
    from starlette.routing import Route
    async def home(request):
        return HTMLResponse("<h1>Psychology 101</h1><p>Coming soon!</p>")
    app = Starlette(routes=[Route("/", home), Route("/{path:path}", home)])
