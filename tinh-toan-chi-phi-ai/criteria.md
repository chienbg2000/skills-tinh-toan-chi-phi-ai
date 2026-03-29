# Tiêu Chí Tính Toán Chi Phí Dự Án AI

Đây là checklist đầy đủ các tiêu chí cần thu thập để tính chi phí dự án AI. Từng mục có công thức tính kèm theo.

---

## 0. 🏛️ Công Thức TCO Tổng Quát (Master Formula)

> Chuẩn ngành quốc tế — áp dụng trước khi đi vào từng hạng mục

```
TCO = Fixed Costs + Σ(Monthly Variable Costs × Duration)

Fixed Costs (one-time):
  = Development + Team Build + Infrastructure Setup + Fine-tuning

Monthly Variable Costs:
  = Infrastructure + LLM API + RAG Pipeline + Agent Overhead
    + AI Coding Tools + Operations + Governance

Grand Total = TCO + Contingency Buffer
```

### Phân Bố Chi Phí Theo Nguyên Tắc Chuẩn
| Hạng mục | Điển hình | Ghi chú |
|---|---|---|
| Development & Build | 30–40% TCO | Nhân lực, kiến trúc, pilot |
| Operations (API, compute) | 40–50% TCO | Chi phí biến đổi hàng tháng |
| Maintenance & Governance | 15–20% TCO | Monitoring, retraining, compliance |

> **Talent là hạng mục lớn nhất:** Thường chiếm 50–70% tổng TCO trong các dự án AI production.

---

## 1. 🏗️ Hạ Tầng (Infrastructure)

### Thông Tin Cần Thu Thập
| Tiêu Chí | Câu Hỏi | Đơn Vị |
|---|---|---|
| Cloud Provider | AWS / GCP / Azure / On-premise? | — |
| Loại compute | CPU / GPU? RAM? | vCPU, GB RAM |
| GPU type | T4 / A10G / A100 / H100? | — |
| Số instance | Bao nhiêu server? | units |
| Uptime | 24/7 hay giờ làm việc? | hours/month |
| Storage | Database, object storage, vector DB | GB |
| Bandwidth | Outbound traffic hàng tháng | GB/month |

### Công Thức
```
Chi phí compute/tháng = (Giá instance/giờ) × (Giờ chạy/tháng) × (Số instances)
Chi phí storage/tháng = (GB lưu trữ) × (Giá/GB)
Chi phí bandwidth/tháng = (GB outbound) × (Giá/GB)
Tổng hạ tầng = Compute + Storage + Bandwidth + Load Balancer + Networking
```

---

## 2. 🤖 API & Model Cost

### Thông Tin Cần Thu Thập
| Tiêu Chí | Câu Hỏi | Đơn Vị |
|---|---|---|
| Model sử dụng | GPT-4o / Claude 3.5 / Gemini 2.0? | — |
| Số request/ngày | Trung bình bao nhiêu request? | req/day |
| Input tokens/request | Prompt trung bình dài bao nhiêu? | tokens |
| Output tokens/request | Response trung bình dài bao nhiêu? | tokens |
| Prompt caching? | có system prompt cố định ≥ 1024 tokens? | yes/no |
| Batch API? | Có tác vụ non-realtime không? | yes/no |
| Tháng hoạt động | Dự án chạy bao nhiêu tháng? | months |

### Công Thức
```
Total input tokens/tháng = requests/ngày × 30 × input_tokens/req
Total output tokens/tháng = requests/ngày × 30 × output_tokens/req
API cost/tháng = (input_tokens/1M × giá_input) + (output_tokens/1M × giá_output)
```

### 💡 Prompt Caching — Giảm Đến 90% Chi Phí Input

> **Kỹ thuật quan trọng nhất** trong tối ưu chi phí production LLM (2025–2026)

**Cách hoạt động:**
- Cache phần **tiền tố cố định** (system prompt, tài liệu nền, tool definitions)
- Các request sau dùng lại cache → bỏ qua bước prefill tốn kém

| Provider | Cache hit price | Giảm % so với thường | Min tokens | TTL |
|---|---|---|---|---|
| OpenAI (auto) | 10% giá input | −90% | 1,024 tokens | 5–10 phút |
| Anthropic (explicit) | 10% giá input | −90% | 1,024 tokens | 5 phút |
| Cache write surcharge | ~125% giá input | — | — | — |

**Công Thức Cache:
```
Chi phí không cache = total_input_tokens × giá_input
Chi phí có cache:
  = cache_write_tokens × (giá_input × 1.25)
    + cached_hit_tokens × (giá_input × 0.10)
    + dynamic_tokens × giá_input

Tiết kiệm % = (1 - static_pct × 0.10 - dynamic_pct) / (static_pct + dynamic_pct) × 100
```

**Quy tắc áp dụng:**
1. Đặt phần **static** (system prompt, docs) lên **trước**
2. Đặt phần **dynamic** (user query, session) ở **cuối**
3. Theo dõi **cache hit rate** — nếu < 50% là prompt cấu trúc sai

**Kết hợp Batch API:**
- Tác vụ không cần real-time → dùng Batch API: giảm thêm **50%** giá
- Prompt Cache + Batch API: có thể tiết kiệm đến **~95%** chi phí input

### Bảng Giá Nhanh (tham khảo resources/pricing_reference.md)
| Model | Input (per 1M tokens) | Output (per 1M tokens) |
|---|---|---|
| GPT-4o | $2.50 | $10.00 |
| GPT-4o mini | $0.15 | $0.60 |
| Claude 3.5 Sonnet | $3.00 | $15.00 |
| Claude 3 Haiku | $0.25 | $1.25 |
| Gemini 2.0 Flash | $0.10 | $0.40 |
| Gemini 1.5 Flash | $0.075 | $0.30 |

### 🎯 Model Tiering Strategy (Giảm 30–60% Chi Phí Agent)

> Dùng model khác nhau cho từng bước thay vì dùng một model flagship cho tất cả

| Bước Agent | Nhiệm vụ | Model Đề Xuất |
|---|---|---|
| Planning / Reasoning | Complex decision making | Claude 3.5 Sonnet / GPT-4o |
| Tool execution | Simple extraction, lookup | Claude 3 Haiku / GPT-4o mini |
| Summarization | Condense results | Gemini 2.0 Flash |
| Embedding | Vector search | text-embedding-3-small |
| Simple classification | Yes/No, routing | GPT-4o mini / Gemini Flash |

---

## 3. 🔍 RAG Pipeline Cost

> Áp dụng cho dự án dùng Retrieval-Augmented Generation (RAG)

### Thông Tin Cần Thu Thập
| Tiêu Chí | Câu Hỏi | Đơn Vị |
|---|---|---|
| Vector DB | Pinecone / Weaviate / Qdrant / pgvector / Chroma? | — |
| Số lượng documents | Bao nhiêu tài liệu cần index? | docs |
| Avg chunk size | Mỗi chunk khoảng bao nhiêu tokens? | tokens/chunk |
| Embedding model | text-embedding-3-small / large / other? | — |
| Retrieval calls/ngày | Bao nhiêu lần search vector DB/ngày? | calls/day |
| Index update frequency | Cập nhật dữ liệu mới thường xuyên không? | lần/tháng |
| Số vectors lưu trữ | Tổng số vectors trong DB? | vectors |

### Công Thức (Chính Thức Từ Nghiên Cứu Quốc Tế)
```
Total RAG cost = Cost_Ingestion + Volume × (Cost_Retrieval + Cost_Generation)

Cost_Ingestion (one-time):
  = total_chunks × avg_tokens_per_chunk / 1M × embedding_price

Cost_Retrieval (per query):
  = query_tokens / 1M × embedding_price
    + vector_db_read_cost

Cost_Generation (per query):
  input = query_tokens + retrieved_context_tokens + system_prompt_tokens
  = (input_tokens/1M × price_in) + (output_tokens/1M × price_out)

# Key insight: retrieved_context là nguyên nhân chính làm input tokens phồng
# 3–5 chunks × 512 tokens = 1,536–2,560 tokens thêm vào mỗi request
```

### Benchmark Thực Tế (2026)
| Quy mô | Model | Chi phí/query | Tổng/10K queries |
|---|---|---|---|
| Nhỏ (context 1K–2K tokens) | GPT-4o mini | $0.0003–$0.001 | $3–$10 |
| Trung bình (context 3K–8K tokens) | GPT-4o | $0.01–$0.05 | $100–$500 |
| Lớn (multi-step + reranking) | Claude 3.5 Sonnet | $0.05–$0.15+ | $500–$1,500+ |

**Điểm kiểm chuẩn thực tế:**
- 10,000 queries/tháng + context vừa: ~$200–$300/tháng (API + vector DB)
- 100,000 queries/tháng + context lớn: $20,000–$50,000/tháng (enterprise)

### Tối Ứu RAG:
- **Semantic caching:** Cache câu hỏi giống nhau → giảm 30–60% LLM calls
- **Smaller chunks:** ít tokens hơn nhưng cần chiến lược retrieval tốt hơn
- **Reranker model:** Dùng model nhỏ để re-rank trước khi đưa vào LLM

### Vector DB Pricing Nhanh
| Platform | Free Tier | Paid (est.) |
|---|---|---|
| Pinecone Serverless | 2GB free | $0.096/GB storage + $0.08/1M reads |
| Weaviate Cloud | 14-day trial | ~$25/mo starter |
| Qdrant Cloud | 1GB free | ~$9/mo 2GB |
| pgvector (self-host) | Free | Tính vào compute |
| Chroma (self-host) | Free | Tính vào compute |

---

## 4. 🦾 AI Agent Multi-Call Cost

> Áp dụng cho AI Agent tự động hóa (LangChain, CrewAI, AutoGen, custom agents)

### Thông Tin Cần Thu Thập
| Tiêu Chí | Câu Hỏi | Đơn Vị |
|---|---|---|
| Tasks/ngày | Bao nhiêu task agent xử lý mỗi ngày? | tasks/day |
| LLM calls/task | Trung bình bao nhiêu lần gọi LLM/task? | calls/task |
| Tool calls/task | Bao nhiêu tool/function call/task? | tools/task |
| Retry rate | Tỷ lệ retry do lỗi? | % |
| Context window | System prompt + history lớn không? | tokens |
| Orchestration model | Dùng model nào để orchestrate? | — |
| Tool execution model | Dùng model nào để execute tools? | — |
| External API tools | Agent gọi API bên ngoài không? | APIs |

### Công Thức
```
Effective calls/task = LLM calls/task × (1 + retry_rate/100)
Total LLM calls/tháng = tasks/ngày × 30 × effective_calls/task
Token multiplier = context_overhead × LLM_calls  # Context tích lũy qua các bước

Agent LLM cost/tháng = total_calls × avg_tokens_per_call / 1M × model_price
Tool API cost/tháng = tool_calls/tháng × external_API_price (nếu có)

Lưu ý: AI Agent thường tốn 3-10× chi phí so với chatbot thông thường cùng lưu lượng
```

### Benchmark Thực Tế (TheAgentCompany Research)
| Loại Task | LLM calls/task | Ghi chú |
|---|---|---|
| Đơn giản, cố định | 1–3 calls | Simple chain, pre-scripted |
| Tự động trung bình | 5–8 calls | ReAct loop thông thường |
| Phức tạp, open-ended | **~27 calls** | Benchmark thực tế complex tasks |
| Multi-agent (supervisor+worker) | ×2–3× thêm | Nhân thêm overhead |

> ⚠️ **Không dùng benchmark trung bình chung!** Chạy 10–20 task mẫu từ production để tính *"Cost per Successful Task"* chính xác nhất.

### Biện Pháp Kiểm Soát Chi Phí Agent
- **Hard limit:** Luôn đặt `max_steps` và `max_total_tokens` để tránh vòng lặp vô hạn
- **Meta-tools:** Gộp chuỗi tool calls phổ biến thành 1 function → bỏ qua reasoning không cần thiết
- **Model Tiering:** Dùng model nhỏ cho planning/summary, flagship chỉ cho quyết định phức tạp
- **Prompt Caching:** Cache system prompt + tool definitions → giảm 70–90% input cost cố định

---

## 5. 💻 AI Coding Tools Cost

> Chi phí cho team dev sử dụng AI assistant để code

### Thông Tin Cần Thu Thập
| Tiêu Chí | Câu Hỏi | Đơn Vị |
|---|---|---|
| Số developer | Bao nhiêu dev dùng tool? | người |
| Tool sử dụng | Cursor / GitHub Copilot / Codeium / Windsurf? | — |
| Tier | Free / Pro / Business / Enterprise? | — |
| Giờ dev/tuần | Mỗi dev làm việc bao nhiêu giờ/tuần? | hours/week |
| % thời gian dùng AI | AI assist khoảng bao nhiêu % thời gian code? | % |
| Mức lương dev | Lương/giờ trung bình của dev? | $/hour |

### Bảng Giá AI Coding Tools
| Tool | Free | Pro | Business/Team |
|---|---|---|---|
| Cursor | Limited | $20/user/month | $40/user/month |
| GitHub Copilot | — | $10/user/month | $19/user/month |
| Windsurf (Codeium) | Limited | $15/user/month | $35/user/month |
| Tabnine | Limited | $12/user/month | $23/user/month |
| Amazon Q Developer | Limited | $19/user/month | — |

### Công Thức ROI
```
Tool cost/tháng = số_dev × giá_tool/tháng
Giờ tiết kiệm/tháng = giờ_dev/tuần × 4 × (% dùng AI / 100) × productivity_gain
  # productivity_gain thường là 20-40% với AI coding tools
Giá trị tiết kiệm/tháng = giờ tiết kiệm × lương_dev/giờ
ROI = (Giá trị tiết kiệm - Tool cost) / Tool cost × 100%
```

---

## 6. 👥 Chi Phí Nhân Lực

### Thông Tin Cần Thu Thập
| Vai Trò | Số Người | Thời Gian (tháng) | Mức Lương/Tháng |
|---|---|---|---|
| ML/AI Engineer | ? | ? | ? |
| Backend Developer | ? | ? | ? |
| Data Engineer | ? | ? | ? |
| MLOps Engineer | ? | ? | ? |
| Product Manager | ? | ? | ? |
| QA/Tester | ? | ? | ? |

### Công Thức
```
Chi phí nhân lực = SUM(số_người × thời_gian × lương/tháng)
```

> **Lưu ý Việt Nam**: Lương AI Engineer thường 25-60M VNĐ/tháng (tùy senior/junior).  
> **USD market**: $60-200/hour cho AI contractors.

---

## 7. ⚙️ Chi Phí Vận Hành

| Hạng Mục | Ước Tính | Ghi Chú |
|---|---|---|
| Monitoring (Datadog/Grafana) | $20–500/month | Tùy quy mô |
| Logging (CloudWatch/ELK) | $10–200/month | Theo GB log |
| CI/CD (GitHub Actions) | $0–50/month | 3000 min free |
| LLM Tracing (Langfuse/LangSmith) | $0–59/month | Self-host miễn phí |
| Security/WAF | $20–200/month | — |
| Domain & SSL | $10–20/year | — |
| Backup & DR | 10–20% compute cost | — |
| **Tiết kiệm hàng năm** | 15–20% init budget | Dành riêng cho maintenance/retraining |

### 🔒 Governance & Security Budget (Thường Bị Bỏ Quên)

> Nguyên tắc chuẩn quốc tế: **5–15% tổng AI budget** cho governance & security

| Hạng Mục | Ứng Dụng Thường | Risk Profile Cao (y tế, tài chính) |
|---|---|---|
| Bias/drift monitoring | 2–5% | 5–10% |
| Security audit & pentest | 1–3% | 3–5% |
| Compliance docs (GDPR, AI Act) | 1–2% | 3–5% |
| Human review / RLHF | 1–3% | 5–10% |
| **Tổng Governance** | **5–10%** | **10–15%** |

> **Chi phí không đầu tư:** Phat hiện lỗi compliance muộn → re-engineer toàn bộ → thường đắt hơn nhiều lần so với đầu tư sớm.

```
Governance budget = Total_monthly_ops × governance_rate%
Ví dụ: ops $1,000/tháng × 8% = $80/tháng cho governance
```

---

## 8. 🛡️ Chi Phí Dự Trù (Contingency)

> Luôn cần có buffer cho các rủi ro không lường trước

### Các Loại Rủi Ro
| Rủi Ro | Mức Độ | Buffer Đề Xuất |
|---|---|---|
| Traffic spike bất ngờ | Cao | +20-30% API cost |
| Giá API tăng đột ngột | Trung bình | +10% total API cost |
| Thay đổi scope dự án | Cao | +15-25% nhân lực |
| Vấn đề kỹ thuật không lường trước | Trung bình | +10% dev time |
| LLM hallucination → cần human review | Cao (cho production) | +5-15% ops cost |
| Compliance / GDPR / data residency | Thấp-Trung | +$500-5000 one-time |

### Công Thức Dự Trù Tổng Thể
```
Mức dự trù theo giai đoạn:
- MVP / PoC:         Buffer = 30% tổng chi phí
- Production mới:    Buffer = 25% tổng chi phí
- Stable production: Buffer = 15% tổng chi phí
- Enterprise scale:  Buffer = 10% tổng chi phí (đã có baseline tốt)

Contingency amount = Total estimated cost × buffer_%
Grand Total = Total estimated cost + Contingency amount
```

---

## Checklist Thu Thập Thông Tin

```
[ ] Loại dự án đã xác định
[ ] Thông tin hạ tầng đã đủ
[ ] Số lượng API calls/tokens ước tính xong
[ ] Đã đánh giá Prompt Caching khả thi không? (system prompt ≥ 1K tokens?)
[ ] Đã xét Model Tiering cho các bước khác nhau?
[ ] Nếu RAG: đã tính cost-per-query và so sánh với benchmark?
[ ] Nếu AI Agent: đã chạy thử 10–20 task mẫu để đo Cost per Successful Task?
[ ] Chi phí nhân lực đã ước tính (bao gồm maintenance/retraining hàng năm)
[ ] Đã tính Governance & Security budget (5–15%)?
[ ] Chi phí vận hành đã tính
[ ] Đã chọn mức dự trù phù hợp (10–30%)
[ ] Đã xuất báo cáo breakdown đầy đủ
```
