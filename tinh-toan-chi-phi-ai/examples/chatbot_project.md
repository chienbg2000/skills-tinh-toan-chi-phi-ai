# Ví Dụ: Dự Án Chatbot Hỗ Trợ Khách Hàng

## Thông Tin Dự Án
- **Tên**: Chatbot CSKH E-commerce
- **Mô tả**: Chatbot hỗ trợ khách hàng 24/7 cho sàn thương mại điện tử, xử lý đơn hàng, chính sách, khiếu nại
- **Quy mô**: 2,000 sessions/ngày, avg 5 messages/session
- **Giai đoạn**: Production stable
- **Thời gian**: 12 tháng

---

## Thu Thập Thông Tin

| Tham số | Giá trị |
|---|---|
| Sessions/ngày | 2,000 |
| Messages/session | 5 (avg) |
| Total messages/ngày | 10,000 |
| Input tokens/message | 500 (system prompt + history + user query) |
| Output tokens/message | 200 |
| Model | GPT-4o mini |

---

## Chi Phí API

| Thống kê | Giá trị |
|---|---|
| Input tokens/tháng | 10,000 × 30 × 500 = 150M tokens |
| Output tokens/tháng | 10,000 × 30 × 200 = 60M tokens |
| Input cost | 150 × $0.15 = $22.50 |
| Output cost | 60 × $0.60 = $36.00 |
| **LLM Cost/tháng** | **$58.50** |

---

## Chi Phí Hạ Tầng

| Thành phần | Cost/tháng |
|---|---|
| App Server (t3.medium × 2) | $60.74 |
| Load Balancer (ALB) | $22 |
| Database (RDS t3.micro) | $15 |
| Redis Cache | $14 |
| CDN (CloudFront) | $5 |
| **Subtotal** | **$116.74** |

---

## Chi Phí Vận Hành

| Thành phần | Cost/tháng |
|---|---|
| Monitoring | $30 |
| CI/CD | $0 (free tier) |
| **Subtotal** | **$30** |

---

## Nhân Lực (Build - 2 tháng)

| Vai trò | Chi phí |
|---|---|
| Full-stack AI Dev (2 tháng) | $6,000 |
| **One-time** | **$6,000** |

---

## Tổng Hợp

### Monthly
| Hạng mục | Cost |
|---|---|
| LLM API | $58.50 |
| Hạ tầng | $116.74 |
| Vận hành | $30.00 |
| **Subtotal** | **$205.24** |
| Dự trù 15% | +$30.79 |
| **TOTAL/tháng** | **~$236** |

### Project (12 tháng)
| Hạng mục | Chi phí |
|---|---|
| Build cost | $6,000 |
| Operation 12 tháng | $205.24 × 12 = $2,463 |
| **GRAND TOTAL** | **$8,463 + 15% = ~$9,733** |

---

## Khuyến Nghị
- GPT-4o mini là lựa chọn tốt: chất lượng đủ cho CSKH, tiết kiệm 83% so với GPT-4o
- Cache session context để giảm token (Redis đã setup)
- Giám sát conversation quality bằng Langfuse (free self-host)
