# Lifecycle Campaign Architect

An AI agent that turns a single user-segment description into a **complete lifecycle marketing campaign** for fintech wallets — built on GreenNode AgentBase for Claw-a-thon 2026.

## Problem
Growth teams at e-wallet / fintech products design activation and retention campaigns manually for every user segment. Each segment (no first transaction, churned, single-feature user...) needs its own channel mix, cadence, copy, incentive logic, and metrics. Doing this by hand takes 1–2 hours per campaign and tends to be inconsistent, often missing abuse guardrails.

## Target users
Growth / CRM / Lifecycle Marketing teams at e-wallets and fintech products.

## How it works
- **Input:** a user segment + a growth problem (e.g. "users who finished KYC 5 days ago but haven't made a first transaction").
- **Processing:** the agent calls `google/gemma-4-31b-it` via GreenNode MaaS, using a system prompt specialized in fintech-wallet growth.
- **Output (structured markdown):**
  - Segment & Problem — the core behavioral barrier
  - Campaign Objective — a single primary metric
  - Channel Sequence — a multi-touch cadence table (Push / Zalo OA / In-app / SMS)
  - Copy — Vietnamese headline + body for each touch
  - Incentive Logic — trigger, value logic, and an abuse guardrail
  - Metrics — primary metric + one guardrail metric

## Architecture
- FastAPI service on port `8080`, health check at `/health`.
- Single-page HTML frontend calling `/api/generate`.
- Deployment: Docker image → GreenNode Container Registry → AgentBase Agent Runtime (Public).

## Environment variables
| Variable | Description |
|----------|-------------|
| `MAAS_API_KEY` | GreenNode MaaS API key (**never commit to the repo**) |
| `MAAS_BASE_URL` | Defaults to `https://maas-llm-aiplatform-hcm.api.vngcloud.vn/v1` |
| `MODEL_NAME` | Defaults to `google/gemma-4-31b-it` |

## Run locally
pip install -r requirements.txt

export MAAS_API_KEY=your_key

uvicorn main:app --host 0.0.0.0 --port 8080

## Value
Cuts building a multi-channel campaign from ~1–2 hours to under a minute, with consistent structure and built-in guardrails. The growth team shifts from writing-from-scratch to review-and-refine, and can run many segments in the time it used to take to do one.
