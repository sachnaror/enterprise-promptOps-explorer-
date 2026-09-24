# Enterprise PromptOps Explorer

An educational, vendor-neutral FastAPI research portal for comparing four enterprise PromptOps operating models:

- Phoenix only
- Langfuse only
- Enterprise Governance Layer + Phoenix
- Enterprise Governance Layer + Langfuse

It is not a prompt registry and does not integrate with, recreate, or compete with Phoenix or Langfuse. It uses static educational content and links to official vendor documentation.

## Advanced Custom Enterprise Layer architecture

The portal compares platforms against an assumed advanced **Custom Enterprise Layer**. It includes the enterprise capabilities below as part of that layer’s architecture. The portal documents this implementation model; it does not expose its operational screens, APIs, provider calls, identity flows, or persistent data features.

- Optional Phoenix/Arize and approved-model provider adapters
- Governed prompt, version, variable-contract, golden-dataset, and dataset-import authoring
- Prompt Playground, controlled experiments, per-case evidence, and evaluator versioning
- Model registry, routing policy, provider settings, cost controls, and execution policy
- SSO, persistent RBAC, configurable approval routes, and policy enforcement
- PostgreSQL, migrations, background jobs, logging, deployment hardening, alerts, retention, exports, and browser-level end-to-end testing

These capabilities are integrated into the Custom Enterprise Layer explorer, architecture comparisons, recommendations, and documentation rather than being presented as a separate roadmap.

## What it covers

- PromptOps lifecycle, governance, evaluation, observability, and release workflow
- Custom Enterprise Layer: approvals, ownership, audit, golden datasets, evaluation harnesses, and controlled releases
- Educational Phoenix and Langfuse explorers
- Detailed feature and architecture comparisons
- Selection guidance and a balanced “Our Recommendation” conclusion
- A modular, future-ready explorer structure for additional platforms

## Run locally

Requires Python 3.12.

```bash
cd /Users/homesachin/Desktop/zoneone/enterprise-promptOps-explorer
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

Open http://127.0.0.1:8001. Port `8000` may already be used by the previously built Enterprise Prompt Management application; using `8001` keeps this portal separate.

## Routes

| Route | Purpose |
|---|---|
| `/` | Dashboard |
| `/enterprise` | Custom Enterprise Layer |
| `/phoenix` | Educational Phoenix explorer |
| `/langfuse` | Educational Langfuse explorer |
| `/features` | Feature comparison |
| `/architectures` | Architecture comparison |
| `/recommended` | Selection guidance |
| `/recommendation` | Balanced conclusion |
| `/documentation` | Practices and official references |

## Architecture

The FastAPI application is intentionally small:

```text
app/main.py                  FastAPI routes and page metadata
app/templates/page.html      Shared Bootstrap shell and navigation
app/static/js/site.js        Modular page content and diagrams
app/static/css/site.css      Enterprise portal styling
```

No database, authentication, live vendor API integration, provider execution, or persistent RBAC is included. Bootstrap is loaded from its CDN; the portal needs internet access only for that styling asset and the outbound official-reference links.

## Fresh-session behavior

The portal has no user account, cookies, database, local storage, session storage, or retained application session. Its responses use `no-store` cache headers and Clear-Site-Data instructions, so opening the portal in a new tab loads the current deployment rather than retained portal state. Browser controls and policies may still manage unrelated browser-wide data outside this local application.

## Source basis and limitations

Vendor capability descriptions are based on the official documentation available during portal creation:

- [Arize Phoenix documentation](https://arize.com/docs/phoenix/)
- [Langfuse documentation](https://langfuse.com/docs)

Product capabilities, plans, deployment choices, security controls, and pricing change over time. Validate them in the relevant official documentation and through a security/architecture review before making a procurement or implementation decision.
