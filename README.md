# Lifecycle Campaign Architect

AI agent sinh **lifecycle campaign hoan chinh** cho vi dien tu/fintech, tu mot mo ta segment + van de tang truong.

## Van de
Growth team vi dien tu mat nhieu thoi gian thu cong de thiet ke campaign activation/retention cho tung nhom user. Moi segment can channel mix, cadence, copy, incentive va metric rieng - lam tay vua cham vua thieu nhat quan.

## Cach hoat dong
- **Input:** mot segment + bai toan (vd: "user KYC xong 5 ngay chua giao dich").
- **Xu ly:** agent goi model `google/gemma-4-31b-it` qua GreenNode MaaS, voi system prompt chuyen biet domain vi dien tu.
- **Output:** campaign co cau truc - Segment & Problem, Objective, Channel Sequence (cadence table), Copy tieng Viet tung touch, Incentive Logic (co abuse guardrail), Metrics (primary + guardrail).

## Kien truc
- FastAPI service, chay port `8080`, health check `/health`.
- Frontend HTML mot trang, goi `/api/generate`.
- Deploy: Docker image -> GreenNode Container Registry -> AgentBase Agent Runtime (Public).

## Bien moi truong
| Bien | Mo ta |
|------|-------|
| `MAAS_API_KEY` | API key GreenNode MaaS (**khong commit vao repo**) |
| `MAAS_BASE_URL` | Mac dinh `https://maas-llm-aiplatform-hcm.api.vngcloud.vn/v1` |
| `MODEL_NAME` | Mac dinh `google/gemma-4-31b-it` |

## Chay local
pip install -r requirements.txt

export MAAS_API_KEY=your_key

uvicorn main:app --host 0.0.0.0 --port 8080

## Gia tri
Rut viec dung mot campaign nhieu kenh tu ~1-2 gio xuong duoi 1 phut, output nhat quan va san guardrail - growth team chi review & tinh chinh thay vi viet tu dau.
