# Ví Dụ: Dự Án RAG Pipeline

## Thông Tin Dự Án
- **Tên**: Hệ Thống Hỏi-Đáp Tài Liệu Nội Bộ (Internal Knowledge Base QA)
- **Mô tả**: RAG system cho phép nhân viên hỏi về chính sách, quy trình công ty từ 5,000 tài liệu PDF
- **Quy mô**: 200 người dùng nội bộ, ~500 câu hỏi/ngày
- **Giai đoạn**: Production (đã stable)
- **Thời gian**: 6 tháng

---

## Chi Phí Hạ Tầng

| Thành phần | Cấu hình | Chi tiết | Cost/tháng |
|---|---|---|---|
| App Server | AWS t3.medium | 730h × $0.0416 | $30.37 |
| Storage (S3) | Lưu PDF gốc | 50GB × $0.023 | $1.15 |
| Cache (Redis) | ElastiCache t3.micro | Query caching | $14.00 |
| **Subtotal** | | | **$45.52** |

---

## Chi Phí API & Model

### LLM (Generation)
| Thông số | Giá trị |
|---|---|
| Model | GPT-4o mini |
| Requests/ngày | 500 |
| System prompt + context retrieved | ~1,500 tokens input |
| Output trung bình | ~400 tokens |
| Input tokens/tháng | 500 × 30 × 1,500 = 22,500,000 tokens |
| Output tokens/tháng | 500 × 30 × 400 = 6,000,000 tokens |
| **LLM Cost/tháng** | (22.5 × $0.15) + (6 × $0.60) = **$3.375 + $3.60 = $6.98** |

### Embedding (Tìm kiếm)
| Thông số | Giá trị |
|---|---|
| Model | text-embedding-3-small |
| Initial ingest | 5,000 docs × 20 chunks × 200 tokens = 20M tokens → **$0.40 (one-time)** |
| Monthly update | +100 docs mới/tháng × 20 chunks × 200 tokens = 400K tokens → **$0.008/tháng** |
| Query embedding | 500 queries/ngày × 30 × 100 tokens = 1.5M tokens → **$0.03/tháng** |

---

## Chi Phí RAG Pipeline (Vector DB)

| Thành phần | Chi tiết | Cost/tháng |
|---|---|---|
| **Vector DB** | Pinecone Serverless | — |
| Storage | 5,000 docs × 20 chunks = 100K vectors, ~0.5GB | $0.048 |
| Read operations | 500 queries/ngày × 30 × top-20 = 300K reads | $0.024 |
| Write operations | 2,000 vectors/tháng (update) | $0.008 |
| **Subtotal RAG** | | **~$0.08/tháng** |

> **Lưu ý**: Scale-up khi document base lớn hơn:  
> - 1M vectors (~5GB) → ~$0.48/tháng storage + reads tương ứng

---

## Chi Phí Vận Hành

| Thành phần | Cost/tháng |
|---|---|
| Monitoring (Langfuse) | $0 (self-host) |
| CI/CD (GitHub Actions) | $0 (free tier) |
| Backup S3 | $2 |
| **Subtotal** | **$2** |

---

## Chi Phí Nhân Lực (Build phase - 2 tháng đầu)

| Vai trò | Thời gian | Chi phí |
|---|---|---|
| AI/ML Engineer | 2 tháng | $6,000 |
| Backend Dev | 1 tháng | $2,500 |
| **Subtotal (one-time)** | | **$8,500** |

---

## Tổng Hợp Chi Phí

### Monthly (sau khi build xong)
| Hạng mục | Cost/tháng |
|---|---|
| Hạ tầng | $45.52 |
| LLM API | $6.98 |
| Embedding (monthly update) | $0.04 |
| Vector DB (Pinecone) | $0.08 |
| Vận hành | $2.00 |
| **SUBTOTAL/tháng** | **$54.62** |
| **Dự trù 15%** | **+$8.19** |
| **TOTAL/tháng** | **~$63** |

### Project Total (6 tháng)
| Phase | Chi phí |
|---|---|
| Build (2 tháng nhân lực) | $8,500 |
| Infrastructure 6 tháng | $54.62 × 6 = $327.72 |
| One-time embedding | $0.40 |
| **GRAND TOTAL (trước dự trù)** | **~$8,828** |
| **Dự trù 15%** | **+$1,324** |
| **GRAND TOTAL** | **~$10,152** |

---

## Phân Tích & Khuyến Nghị

| Khuyến nghị | Tiết kiệm ước tính |
|---|---|
| Dùng cache query results (Redis) | -40% LLM calls → tiết kiệm ~$2.8/tháng |
| Giảm chunk overlap, tối ưu retrieval | -20% context tokens |
| Dùng Gemini 1.5 Flash thay GPT-4o mini | Tương đương cost, context 1M |
| Self-host pgvector thay Pinecone | Tiết kiệm $0 (đã rất rẻ ở scale này) |

**Kết luận**: Đây là loại dự án có chi phí API **rất thấp** do dùng GPT-4o mini và embedding nhỏ. Chi phí chủ yếu là nhân lực build ban đầu.
