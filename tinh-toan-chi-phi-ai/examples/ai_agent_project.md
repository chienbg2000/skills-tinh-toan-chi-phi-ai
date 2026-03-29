# Ví Dụ: Dự Án AI Agent (Multi-Call)

## Thông Tin Dự Án
- **Tên**: AI Research Agent — Tự Động Nghiên Cứu & Tổng Hợp Báo Cáo
- **Mô tả**: Agent tự động tìm kiếm web, đọc tài liệu, phân tích dữ liệu và tạo báo cáo nghiên cứu theo yêu cầu
- **Framework**: LangGraph + Claude 3.5 Sonnet
- **Quy mô**: 50 tasks/ngày (mỗi task = 1 báo cáo hoàn chỉnh)
- **Giai đoạn**: Production
- **Thời gian**: 12 tháng

---

## Phân Tích Agent Architecture

### Luồng xử lý 1 task (1 báo cáo)
```
User request
    → [1] Planning LLM call          (~2,000 input + 500 output tokens)
    → [2] Web Search Tool (Tavily)   (3-5 searches)
    → [3] Analysis LLM call          (~4,000 input + 1,000 output tokens)  
    → [4] RAG Retrieval (nếu có)     (context từ knowledge base)
    → [5] Draft Generation           (~5,000 input + 2,000 output tokens)
    → [6] Self-review LLM call       (~7,000 input + 500 output tokens)
    → [7] Final Output               (~8,000 input + 3,000 output tokens)
    ✓ DONE — avg 7 LLM calls/task
```

### Tham Số Agent
| Tham số | Giá trị |
|---|---|
| Avg LLM calls/task | 7 |
| Retry rate (tool errors) | 15% |
| Effective LLM calls/task | 7 × 1.15 = **8.05** |
| Avg input tokens/call | ~4,000 tokens |
| Avg output tokens/call | ~1,143 tokens |
| Tasks/ngày | 50 |
| Tasks/tháng | 1,500 |

---

## Chi Phí API & Model

### Main Orchestration Model (Claude 3.5 Sonnet)
| Thống kê | Giá trị |
|---|---|
| Total LLM calls/tháng | 1,500 × 8.05 = 12,075 calls |
| Total input tokens/tháng | 12,075 × 4,000 = **48,300,000 tokens** |
| Total output tokens/tháng | 12,075 × 1,143 = **13,801,725 tokens** |
| LLM cost/tháng | (48.3 × $3.00) + (13.8 × $15.00) |
| **LLM TOTAL** | = **$144.90 + $207.03 = $351.93** |

> ⚠️ **So sánh với chatbot thông thường**:  
> Chatbot 50 requests/ngày = 50 × 30 = 1,500 LLM calls → ~$62/tháng  
> **Agent 50 tasks/ngày = 12,075 LLM calls → $352/tháng (5.7× đắt hơn)**

### Tool Costs
| Tool | Chi tiết | Cost/tháng |
|---|---|---|
| Tavily Search API | 4 searches/task × 1,500 tasks = 6,000 searches | $60 (1000 searches = $10) |
| Code Execution (E2B) | 500 tasks có code | $25 |
| **Subtotal Tools** | | **$85** |

---

## Chi Phí Hạ Tầng

| Thành phần | Chi tiết | Cost/tháng |
|---|---|---|
| App Server | t3.large (agent orchestration) | $60.74 |
| Queue (SQS/Redis) | Task queuing | $5 |
| Database (RDS PostgreSQL) | Agent state persistence | $25 |
| Storage | Artifacts, reports | $5 |
| **Subtotal** | | **$95.74** |

---

## Chi Phí RAG (nội bộ knowledge base)

| Thành phần | Cost/tháng |
|---|---|
| Pinecone (50K vectors) | $4.80 |
| Embedding updates | $0.50 |
| **Subtotal** | **$5.30** |

---

## Chi Phí Vận Hành

| Thành phần | Cost/tháng |
|---|---|
| LangSmith (tracing) | $39 |
| Monitoring + Alerts | $30 |
| CI/CD | $20 |
| **Subtotal** | **$89** |

---

## Chi Phí Nhân Lực (Build phase - 3 tháng)

| Vai trò | Thời gian | Chi phí |
|---|---|---|
| AI Engineer (agent design) | 3 tháng | $9,000 |
| Backend Dev | 2 tháng | $5,000 |
| QA/Tester | 1 tháng | $2,000 |
| **Subtotal (one-time)** | | **$16,000** |

---

## Tổng Hợp Chi Phí

### Monthly (operating cost sau build)
| Hạng mục | Cost/tháng | % |
|---|---|---|
| LLM API (Claude 3.5 Sonnet) | $351.93 | 55% |
| Tool APIs (Tavily, E2B) | $85.00 | 13% |
| Hạ tầng | $95.74 | 15% |
| RAG Pipeline | $5.30 | 1% |
| Vận hành & Monitoring | $89.00 | 14% |
| **SUBTOTAL/tháng** | **$627** | 100% |
| **Dự trù 25%** | **+$157** | — |
| **TOTAL/tháng** | **~$784** | — |

### Project Total (12 tháng)
| Phase | Chi phí |
|---|---|
| Build (3 tháng nhân lực) | $16,000 |
| Operations 12 tháng | $627 × 12 = $7,524 |
| **GRAND TOTAL (trước dự trù)** | **$23,524** |
| **Dự trù 25%** | **+$5,881** |
| **GRAND TOTAL** | **~$29,405** |

---

## Phân Tích Chi Phí Per Task

| Metric | Giá trị |
|---|---|
| Cost/task (operating only) | $627 / 1,500 = **$0.42/task** |
| Cost/task (với dự trù) | **$0.52/task** |
| LLM cost chiếm | 56% tổng operating cost |

---

## Chiến Lược Tối Ưu Chi Phí

| Chiến lược | Tiết kiệm |
|---|---|
| **Dùng Claude 3 Haiku** cho steps 1,6 (planning/review) | -30% LLM cost → tiết kiệm ~$106/tháng |
| **Cache kết quả** cho queries giống nhau | -20% tool calls |
| **Giảm retry** bằng better error handling | -10% LLM calls |
| **Streaming output** thay vì wait full response | Giảm latency, không giảm cost |
| **Parallel tool execution** | Giảm latency nhưng không giảm cost |

**Sau tối ưu**: ~$450/tháng → tiết kiệm ~$177/tháng (~28%)

---

## So Sánh Model Lựa Chọn

| Model | LLM Cost/month | Chất lượng | Ghi chú |
|---|---|---|---|
| Claude 3.5 Sonnet (all steps) | $352 | ⭐⭐⭐⭐⭐ | Baseline |
| GPT-4o (all steps) | $298 | ⭐⭐⭐⭐⭐ | Rẻ hơn 15% |
| Mixed (Sonnet + Haiku) | $215 | ⭐⭐⭐⭐ | **Recommended** |
| Gemini 1.5 Pro (all steps) | $180 | ⭐⭐⭐⭐ | Context 2M, tốt cho documents dài |
