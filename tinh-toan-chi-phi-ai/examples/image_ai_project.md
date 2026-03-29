# Ví Dụ: Dự Án Image AI

## Thông Tin Dự Án
- **Tên**: AI Tạo Ảnh Sản Phẩm cho E-commerce
- **Mô tả**: Tạo ảnh background cho sản phẩm, remove background, upscale ảnh tự động cho catalog
- **Quy mô**: 5,000 ảnh/ngày
- **Stack**: DALL-E 3 + GPT-4o Vision + AWS Lambda
- **Thời gian**: 6 tháng

---

## Chi Phí API Image

### Image Generation (DALL-E 3)
| Thông số | Giá trị |
|---|---|
| Ảnh generate/ngày | 2,000 |
| Resolution | 1024×1024 (standard) |
| Giá/ảnh | $0.04 |
| **Cost/ngày** | $80 |
| **Cost/tháng** | **$2,400** |

### Image Analysis (GPT-4o Vision)
| Thông số | Giá trị |
|---|---|
| Ảnh analyze/ngày | 5,000 |
| Tokens/image (input) | ~1,000 tokens (image + text) |
| Tokens output | ~200 tokens |
| Input cost/tháng | 5,000 × 30 × 1,000 / 1M × $2.50 = $375 |
| Output cost/tháng | 5,000 × 30 × 200 / 1M × $10 = $300 |
| **Vision Cost/tháng** | **$675** |

### Background Removal (Remove.bg API)
| Thông số | Giá trị |
|---|---|
| Images/ngày | 5,000 |
| Giá/image | $0.012 (bulk tier) |
| **Cost/tháng** | **$1,800** |

---

## Chi Phí Hạ Tầng

| Thành phần | Cost/tháng |
|---|---|
| AWS Lambda (processing) | $50 |
| S3 (ảnh storage, 10TB) | $230 |
| CloudFront CDN | $85 |
| SQS (queue) | $10 |
| **Subtotal** | **$375** |

---

## Tổng Hợp

### Monthly
| Hạng mục | Cost |
|---|---|
| Image Generation (DALL-E 3) | $2,400 |
| Vision Analysis (GPT-4o) | $675 |
| Background Removal | $1,800 |
| Hạ tầng | $375 |
| **SUBTOTAL** | **$5,250** |
| Dự trù 20% | +$1,050 |
| **TOTAL/tháng** | **~$6,300** |

---

## Phương Án Thay Thế Giảm Chi Phí

| Phương án | Cost/tháng | Tiết kiệm |
|---|---|---|
| DALL-E 3 full | $2,400 | Baseline |
| Stable Diffusion self-host (A10G GPU) | ~$300 | -87% |
| Midjourney API (khi có) | ~$1,200 | -50% |
| Replicate (SDXL) | ~$500 | -79% |

**Khuyến nghị**: Với volume 2,000 ảnh/ngày, self-host Stable Diffusion tiết kiệm ~$2,100/tháng.
