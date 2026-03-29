# Ví Dụ: Dự Án Fine-tuning LLM

## Thông Tin Dự Án
- **Tên**: Fine-tuning GPT-4o mini cho phân loại hợp đồng pháp lý
- **Mô tả**: Fine-tune model nhỏ để phân loại và trích xuất thông tin từ hợp đồng tiếng Việt, thay thế prompt engineering phức tạp
- **Dataset**: 10,000 cặp (hợp đồng → label/extracted info)
- **Inference sau fine-tuning**: 500 hợp đồng/ngày
- **Thời gian**: 3 tháng (1 tháng build + 2 tháng production)

---

## Phase 1: Fine-tuning Cost (One-time)

### Chuẩn Bị Dữ Liệu
| Hạng mục | Chi tiết | Cost |
|---|---|---|
| Data annotation (nhân công) | 5 người × 10 ngày | $1,500 |
| Data cleaning/preprocessing | AI Engineer 2 tuần | $1,500 |
| Dataset storage | $0 | — |

### Training Cost (OpenAI Fine-tuning)
| Thông số | Giá trị |
|---|---|
| Model | GPT-4o mini |
| Training examples | 10,000 |
| Avg tokens/example | 800 tokens (input + output) |
| Total training tokens | 8,000,000 tokens |
| Training price | $3.00 per 1M tokens |
| **Training cost** | **$24.00** |
| Training epochs | 3 |
| **Total Training** | **$72.00** |

### Validation & Iterations
| Hạng mục | Chi tiết | Cost |
|---|---|---|
| Evaluation runs | 3 iterations | $21.60 |
| Prompt experiments | 50K tokens | $0.75 |

---

## Phase 2: Inference Cost (After Fine-tuning)

### Production Inference
| Thông số | Giá trị |
|---|---|
| Model | Fine-tuned GPT-4o mini |
| Fine-tuned inference price | Input: $0.30/1M, Output: $1.20/1M |
| Contracts/ngày | 500 |
| Input tokens/contract | 2,000 (hợp đồng + instruction) |
| Output tokens/contract | 300 (structured extraction) |
| Input tokens/tháng | 500 × 30 × 2,000 = 30M tokens |
| Output tokens/tháng | 500 × 30 × 300 = 4.5M tokens |
| **Inference cost/tháng** | (30 × $0.30) + (4.5 × $1.20) = **$9 + $5.40 = $14.40** |

---

## Chi Phí Hạ Tầng

| Thành phần | Cost/tháng |
|---|---|
| App Server (t3.small) | $15.18 |
| Database | $15 |
| Storage (hợp đồng) | $5 |
| **Subtotal** | **$35.18** |

---

## So Sánh: Fine-tuned vs Prompt Engineering

| Phương án | Cost/tháng | Chất lượng |
|---|---|---|
| GPT-4o (prompt engineering) | $150/tháng | ⭐⭐⭐⭐ |
| GPT-4o mini (prompt engineering) | $30/tháng | ⭐⭐⭐ |
| **Fine-tuned GPT-4o mini** | **$14.40/tháng** | **⭐⭐⭐⭐⭐** |

**Kết luận**: Fine-tuning giúp giảm 90% cost so với GPT-4o trong khi tăng accuracy cho domain-specific tasks.

---

## Tổng Hợp Chi Phí Dự Án (3 tháng)

| Hạng mục | Cost |
|---|---|
| Data preparation | $3,000 |
| Fine-tuning (training) | $72 + $21.60 = $93.60 |
| AI Engineer (1 tháng) | $3,000 |
| Production inference (2 tháng) | $14.40 × 2 = $28.80 |
| Infrastructure (3 tháng) | $35.18 × 3 = $105.54 |
| **TOTAL trước dự trù** | **$6,227** |
| **Dự trù 20%** | **+$1,245** |
| **GRAND TOTAL** | **~$7,472** |

---

## Khuyến Nghị
- Fine-tuning **rất hiệu quả** cho domain-specific tasks (pháp lý, y tế, tài chính)
- Cần ít nhất 1,000-10,000 examples chất lượng cao
- Lưu fine-tuned model ID cẩn thận, không thể recover nếu mất
- Nên fine-tune lại mỗi 3-6 tháng khi có thêm data
