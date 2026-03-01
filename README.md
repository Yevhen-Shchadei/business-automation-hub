# Business Automation Hub (skeleton)

Minimal automation backend: run a workflow (stub), persist run history, and expose API.

## Quickstart
1) Create .env from example
\\\ash
cp .env.example .env
\\\

2) Start
\\\ash
docker compose up --build
\\\

Open:
- http://localhost:8000/health
- http://localhost:8000/docs

## API
### Run workflow
\\\ash
curl -X POST http://localhost:8000/workflows/run \
  -H "Content-Type: application/json" \
  -d '{"name":"lead_intake","payload":{"email":"test@example.com","source":"site"}}'
\\\

### History
\\\ash
curl http://localhost:8000/workflows/history?limit=20
\\\

## Roadmap
- API key auth
- integrations: Telegram/email/webhooks
- background jobs (Redis/Celery)
- dashboard
