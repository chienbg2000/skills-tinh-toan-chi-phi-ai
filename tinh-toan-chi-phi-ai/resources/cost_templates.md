# Template Báo Cáo Chi Phí Dự Án AI

---

## TEMPLATE 1: Báo Cáo Tóm Tắt (Executive Summary)

```
====================================================
      BÁO CÁO ƯỚC TÍNH CHI PHÍ DỰ ÁN AI
====================================================
Tên dự án     : [Tên dự án]
Loại dự án    : [Chatbot / RAG / AI Agent / Image AI / Fine-tuning]
Ngày ước tính : [DD/MM/YYYY]
Thời gian     : [X tháng]
Giai đoạn     : [MVP / Production / Scale]
----------------------------------------------------

TỔNG CHI PHÍ ƯỚC TÍNH
─────────────────────────────────────────────────
  Chi phí hàng tháng     :  $X,XXX
  Chi phí toàn dự án     :  $XX,XXX
  Chi phí dự trù (XX%)   :  +$X,XXX
  ─────────────────────────────────────────────
  GRAND TOTAL             :  $XX,XXX
─────────────────────────────────────────────────

BREAKDOWN THEO HẠNG MỤC/THÁNG
  🏗️  Hạ tầng             :  $X,XXX  (XX%)
  🤖  API & Model          :  $X,XXX  (XX%)
  🔍  RAG Pipeline         :  $XXX    (XX%)   [nếu có]
  🦾  AI Agent overhead    :  $XXX    (XX%)   [nếu có]
  💻  AI Coding Tools      :  $XXX    (XX%)   [nếu có]
  👥  Nhân lực             :  $X,XXX  (XX%)
  ⚙️  Vận hành             :  $XXX    (XX%)
  🛡️  Dự trù               :  $XXX    (XX%)
  ─────────────────────────────────────────────
  TOTAL/THÁNG              :  $X,XXX  (100%)

KHUYẾN NGHỊ
  - [Khuyến nghị 1 để tối ưu chi phí]
  - [Khuyến nghị 2 về lựa chọn model/tier]
  - [Khuyến nghị 3 về scaling strategy]
====================================================
```

---

## TEMPLATE 2: Breakdown Chi Tiết

```markdown
# Chi Phí Dự Án: [Tên]

## 1. Hạ Tầng (Infrastructure)
| Thành phần | Cấu hình | Giờ/tháng | Đơn giá | Thành tiền |
|---|---|---|---|---|
| Web Server | t3.medium | 730h | $0.0416/h | $30.37 |
| GPU Instance | g4dn.xlarge | 100h | $0.526/h | $52.60 |
| Storage | 100GB S3 | — | $0.023/GB | $2.30 |
| Bandwidth | 50GB out | — | $0.09/GB | $4.50 |
| **SUBTOTAL** | | | | **$89.77** |

## 2. API & Model Cost
| Model | Requests/ngày | Input tokens | Output tokens | Cost/tháng |
|---|---|---|---|---|
| GPT-4o | 1,000 | 500 | 300 | $XXX |
| text-embedding-3-small | 500 | 200 | — | $XXX |
| **SUBTOTAL** | | | | **$XXX** |

## 3. RAG Pipeline [nếu áp dụng]
| Thành phần | Chi tiết | Cost/tháng |
|---|---|---|
| Vector DB (Pinecone) | 5GB storage | $48 |
| Embedding (initial ingest) | 100K chunks | $2 (one-time) |
| Embedding (monthly update) | 5K new docs | $0.10 |
| Retrieval calls | 30K calls/tháng | $2.40 |
| **SUBTOTAL** | | **$52.50** |

## 4. AI Agent Overhead [nếu áp dụng]
| Thành phần | Chi tiết | Cost/tháng |
|---|---|---|
| Extra LLM calls (5 steps/task) | 5× base cost | $XXX |
| Tool execution overhead | 20% retry rate | +$XX |
| Orchestration model | Smaller model | $XX |
| **SUBTOTAL** | | **$XXX** |

## 5. AI Coding Tools [nếu áp dụng]
| Tool | Số dev | Tier | Cost/tháng |
|---|---|---|---|
| Cursor | 3 devs | Pro ($20) | $60 |
| GitHub Copilot | 3 devs | Business ($19) | $57 |
| **SUBTOTAL** | | | **$117** |

## 6. Nhân Lực
| Vai trò | Số người | Tháng | Lương/tháng | Thành tiền |
|---|---|---|---|---|
| AI Engineer | 1 | 3 | $3,000 | $9,000 |
| Backend Dev | 1 | 3 | $2,000 | $6,000 |
| **SUBTOTAL** | | | | **$15,000** |

## 7. Vận Hành
| Thành phần | Cost/tháng |
|---|---|
| Monitoring (Grafana Cloud) | $30 |
| CI/CD (GitHub Actions) | $20 |
| Logging | $15 |
| **SUBTOTAL** | **$65** |

---
## TỔNG HỢP
| Hạng mục | Cost/tháng | Cost toàn dự án (3 tháng) |
|---|---|---|
| Hạ tầng | $90 | $270 |
| API & Model | $XXX | $XXX |
| RAG Pipeline | $52 | $156 |
| AI Agent | $XXX | $XXX |
| AI Coding Tools | $117 | $351 |
| Nhân lực | $5,000 | $15,000 |
| Vận hành | $65 | $195 |
| **SUBTOTAL** | **$X,XXX** | **$XX,XXX** |
| Dự trù (25%) | **$XXX** | **$X,XXX** |
| **GRAND TOTAL** | **$X,XXX** | **$XX,XXX** |
```

---

## TEMPLATE 3: So Sánh Phương Án

```markdown
# So Sánh Chi Phí Các Phương Án

| Tiêu chí | Phương án A (Tiết kiệm) | Phương án B (Cân bằng) | Phương án C (Hiệu suất cao) |
|---|---|---|---|
| LLM Model | GPT-4o mini | GPT-4o | Claude 3.5 Sonnet |
| Vector DB | pgvector (self-host) | Qdrant Cloud | Pinecone |
| Hosting | Railway / Render | AWS EC2 | AWS ECS + ALB |
| AI Coding | GitHub Copilot | Cursor Pro | Cursor Business |
| **Chi phí/tháng** | **~$500** | **~$1,200** | **~$2,500** |
| Chất lượng | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Scalability | Thấp | Trung | Cao |
| **Khuyến nghị** | MVP/PoC | Production | Enterprise |
```

---

## TEMPLATE 4: Monthly Cost Tracker

```
THÁNG | HẠ TẦNG | API COST | RAG | AGENT | NHÂN LỰC | VẬN HÀNH | CONTINGENCY | TOTAL
------|---------|---------|-----|-------|----------|---------|------------|------
T1    |         |         |     |       |          |         |            |
T2    |         |         |     |       |          |         |            |
T3    |         |         |     |       |          |         |            |
TOTAL |         |         |     |       |          |         |            |
```
