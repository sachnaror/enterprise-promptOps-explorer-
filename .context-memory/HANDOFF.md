# Enterprise PromptOps Explorer — Context Memory

## Purpose

Enterprise PromptOps Explorer is a local, static, educational FastAPI portal for architects, engineering managers, AI teams, and business stakeholders. It compares four PromptOps operating models:

1. Phoenix only
2. Langfuse only
3. Enterprise Governance Layer + Phoenix
4. Enterprise Governance Layer + Langfuse

It is **not** a prompt registry application, vendor product clone, or live Phoenix/Langfuse integration. It explains capabilities, operating models, strengths, limitations, and architectural tradeoffs.

## Current status

The research portal is implemented and working locally. Its comparisons assume an advanced Custom Enterprise Layer, while the portal itself remains a static architecture reference rather than the operational product.

- Dashboard, Custom Enterprise Layer, Phoenix Explorer, Langfuse Explorer, Feature Comparison, Architecture Comparison, Recommended Architecture, Our Recommendation, and Documentation pages exist.
- Phoenix and Langfuse explorer pages are clearly labelled as educational, non-product UIs.
- Vendor capability statements are based on official Arize Phoenix and Langfuse documentation, with direct reference links in the portal and README.
- There is no authentication, database, user data, external vendor API call, or live telemetry collection.
- The portal is intentionally stateless: it uses no cookies, local storage, session storage, or server-side session. Responses send no-store/no-cache headers and Clear-Site-Data instructions so reopening it loads the current deployment rather than a retained application session.
- FastAPI routes, JavaScript syntax, and browser rendering were verified during the initial build.
- Advanced Custom Enterprise Layer context has been integrated across the portal; it is not a separate roadmap page.

## Key decisions

- **Technology:** Python 3.12, FastAPI, Jinja templates, Bootstrap 5, vanilla JavaScript, and CSS. No React.
- **Design intent:** an internal enterprise research portal, not a marketing site. Keep it calm, readable, professional, and vendor-neutral.
- **Enterprise Layer boundary:** it is a thin governance/control-plane pattern for ownership, approvals, audit, compliance, release controls, and organisation-specific workflow. Do not turn it into a duplicate prompt registry.
- **Recommendation:** there is no universal winner. Phoenix suits observability-first work; Langfuse suits prompt lifecycle operations. For large regulated enterprises, an advanced Custom Enterprise Layer plus Phoenix or Langfuse is the recommended architecture.
- **Comparison UX:** the Feature Comparison page uses green bulb icons for directly available capabilities and red crosses for capabilities not provided as a native enterprise function. Feature names are bold. The capability columns are Custom Enterprise Layer, Phoenix, and Langfuse.
- **Advanced-layer rule:** green bulbs in the Custom Enterprise Layer comparison column describe the assumed advanced enterprise implementation. They must not be represented as live features of this static research portal.
- **Advanced-layer scope:** provider/Phoenix adapters, governed authoring, playground and experiment evidence, model routing, SSO/RBAC/policy, PostgreSQL/operations, reporting/alerts/retention, and E2E testing are integrated architectural capabilities of the layer.
- **Comparison consistency:** because the advanced layer includes a governed Prompt Playground with variable rendering and controlled comparison, its Prompt Playground capability is shown as available alongside Phoenix and Langfuse.

## Project layout

```text
app/main.py                 FastAPI routing and page metadata
app/templates/page.html     Shared application shell and navigation
app/static/js/site.js       Page content, comparisons, and architecture diagrams
app/static/css/site.css     Enterprise portal visual system
requirements.txt            Runtime dependencies
README.md                   Setup, routes, scope, and source basis
.context-memory/HANDOFF.md This durable project handoff
```

## Running locally

Use the project virtual environment and port 8001:

```bash
cd /Users/homesachin/Desktop/zoneone/enterprise-promptOps-explorer
source .venv/bin/activate
uvicorn app.main:app --reload --port 8001
```

Open `http://127.0.0.1:8001`.

Port 8000 may be occupied by the older Enterprise Prompt Management/AI Control Center project. Do not confuse that application with this portal.

## Validation baseline

- `python3.12 -m compileall -q app`
- `node --check app/static/js/site.js`
- Verify `/`, `/enterprise`, `/phoenix`, `/langfuse`, `/features`, `/architectures`, `/recommended`, `/recommendation`, `/documentation`, and `/health` return HTTP 200.
- Verify application responses contain `Cache-Control: no-store, no-cache, must-revalidate, max-age=0`.
- Visually inspect the Dashboard and Feature Comparison page in a browser after UI changes.

## Safe next steps

- Add a new platform explorer by adding a page entry in `app/main.py`, navigation in `page.html`, and its content in `site.js`.
- Treat the Custom Enterprise Layer explorer and integrated architecture comparisons as the source of truth for its assumed advanced capabilities.
- Revalidate any vendor-feature statement against official documentation before changing the comparison.
- Keep this portal static unless a deliberate decision is made to add persistence, authentication, or live integrations.
- Preserve the stateless fresh-session behavior unless the user explicitly requests persistence; any future stateful feature must document its cookie, storage, retention, and logout semantics.
- Update this handoff after meaningful scope, design, validation, source, or operational changes.

## Constraints

- Do not claim the portal is Phoenix or Langfuse, or that it is connected to either service.
- Do not present platform configuration as a replacement for enterprise business approvals, compliance controls, or bespoke audit workflow.
- Do not add vendor claims based on unofficial blogs, marketing pages, or assumptions.
- Do not build operational UI, API, identity, database, provider, or deployment features unless explicitly requested in a future implementation phase.
