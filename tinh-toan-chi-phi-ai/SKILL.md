---
name: tinh-toan-chi-phi-ai
description: Tính toán và ước tính chi phí toàn diện cho các dự án AI, bao gồm hạ tầng, API, RAG pipeline, AI Agent multi-call, công cụ AI coding, nhân lực, vận hành và chi phí dự trù (contingency).
---

# Skill: Tính Toán Chi Phí Dự Án AI

## Mục Tiêu
Skill này giúp AI agent thu thập thông tin từ người dùng và tính toán chi phí **toàn diện** cho các dự án AI, với breakdown rõ ràng theo từng hạng mục.

---

## Quy Trình Sử Dụng

### Bước 1: Xác Định Loại Dự Án
Hỏi người dùng về loại dự án (có thể chọn nhiều):
- `CHATBOT` — Chatbot hỗ trợ khách hàng, trợ lý ảo
- `RAG` — Retrieval-Augmented Generation với vector DB
- `AI_AGENT` — AI Agent tự động hóa tác vụ, multi-step reasoning
- `IMAGE_AI` — Xử lý ảnh, computer vision, image generation
- `LLM_FINETUNING` — Fine-tuning mô hình ngôn ngữ
- `CUSTOM_MODEL` — Huấn luyện mô hình từ đầu

### Bước 2: Thu Thập Thông Tin Theo Từng Tiêu Chí
Sử dụng [`criteria.md`](./criteria.md) làm checklist để hỏi người dùng.

### Bước 3: Tính Toán Chi Phí
Chạy script hoặc tính thủ công theo các công thức trong `criteria.md`.

> **Agent instruction**: Chạy lệnh sau từ thư mục gốc của skill (thường là `<workspace>/tinh-toan-chi-phi-ai/`). Nếu cần dùng absolute path, thay `<skill_dir>` bằng đường dẫn thực tế đến thư mục này.

```bash
# Tương tác (hỏi từng thông tin)
python <skill_dir>/scripts/calculate_cost.py

# Test nhanh với dữ liệu mẫu AI Agent
python <skill_dir>/scripts/calculate_cost.py --test
```

### Bước 4: Xuất Báo Cáo
Output gồm:
- **Tổng chi phí hàng tháng** (monthly)
- **Tổng chi phí theo dự án** (project lifetime)
- **Breakdown từng hạng mục**
- **Chi phí dự trù** (contingency buffer)
- **Khuyến nghị tối ưu chi phí**

---

## Các Hạng Mục Chi Phí Chính

| Hạng Mục | Mô Tả |
|---|---|
| 🏗️ Hạ tầng | Server, cloud, GPU, storage, bandwidth |
| 🤖 API & Model | Token cost, embedding, image generation |
| 🔍 RAG Pipeline | Vector DB, chunking, retrieval calls |
| 🦾 AI Agent | Tool calls, orchestration, retry overhead |
| 💻 AI Coding Tools | Cursor, Copilot cho team dev |
| 👥 Nhân lực | Lương dev, MLOps, data engineer |
| ⚙️ Vận hành | Monitoring, CI/CD, bảo trì |
| 🛡️ Dự trù (Contingency) | Buffer cho rủi ro, spike, giá API tăng |

---

## Ví Dụ Tham Khảo
- [`examples/chatbot_project.md`](./examples/chatbot_project.md)
- [`examples/rag_project.md`](./examples/rag_project.md)
- [`examples/ai_agent_project.md`](./examples/ai_agent_project.md)
- [`examples/image_ai_project.md`](./examples/image_ai_project.md)
- [`examples/llm_finetuning_project.md`](./examples/llm_finetuning_project.md)

## Bảng Giá Tham Khảo
- [`resources/pricing_reference.md`](./resources/pricing_reference.md)

## Template Báo Cáo
- [`resources/cost_templates.md`](./resources/cost_templates.md)
