# Bảng Giá Tham Khảo AI Services

> Cập nhật: Q1 2026. Giá có thể thay đổi, luôn kiểm tra tại trang chính thức.

---

## 1. LLM API Pricing

### OpenAI
| Model | Input (per 1M tokens) | Output (per 1M tokens) | Context |
|---|---|---|---|
| GPT-4o | $2.50 | $10.00 | 128K |
| GPT-4o mini | $0.15 | $0.60 | 128K |
| GPT-4 Turbo | $10.00 | $30.00 | 128K |
| GPT-3.5 Turbo | $0.50 | $1.50 | 16K |
| o1 | $15.00 | $60.00 | 200K |
| o1-mini | $1.10 | $4.40 | 128K |
| o3-mini | $1.10 | $4.40 | 200K |

### Anthropic Claude
| Model | Input (per 1M tokens) | Output (per 1M tokens) | Context |
|---|---|---|---|
| Claude 3.5 Sonnet | $3.00 | $15.00 | 200K |
| Claude 3.5 Haiku | $0.80 | $4.00 | 200K |
| Claude 3 Opus | $15.00 | $75.00 | 200K |
| Claude 3 Haiku | $0.25 | $1.25 | 200K |

### Google Gemini
| Model | Input (per 1M tokens) | Output (per 1M tokens) | Context |
|---|---|---|---|
| Gemini 2.0 Flash | $0.10 | $0.40 | 1M |
| Gemini 2.0 Flash-Lite | $0.075 | $0.30 | 1M |
| Gemini 1.5 Pro | $1.25 | $5.00 | 2M |
| Gemini 1.5 Flash | $0.075 | $0.30 | 1M |
| Gemini 1.0 Pro | $0.50 | $1.50 | 32K |

### AWS Bedrock
| Model | Input (per 1M tokens) | Output (per 1M tokens) |
|---|---|---|
| Claude 3.5 Sonnet (via Bedrock) | $3.00 | $15.00 |
| Llama 3.1 70B | $0.72 | $0.72 |
| Llama 3.1 405B | $2.40 | $2.40 |
| Titan Text G1 Express | $0.20 | $0.60 |

### Azure OpenAI
Giá tương đương OpenAI + regional availability.
| Model | Region | Input | Output |
|---|---|---|---|
| GPT-4o | EastUS | $2.50 | $10.00 |
| GPT-4o mini | EastUS | $0.165 | $0.66 |

---

## 2. Embedding Model Pricing

| Provider | Model | Giá per 1M tokens |
|---|---|---|
| OpenAI | text-embedding-3-small | $0.020 |
| OpenAI | text-embedding-3-large | $0.130 |
| OpenAI | ada-002 | $0.100 |
| Google | text-embedding-004 | $0.025 |
| Cohere | embed-v3 english | $0.100 |
| AWS Bedrock | Titan Embeddings V2 | $0.020 |
| Self-hosted (sentence-transformers) | — | Free (chỉ tính compute) |

---

## 3. Vector Database Pricing

| Platform | Free Tier | Starter | Production |
|---|---|---|---|
| **Pinecone Serverless** | 2GB free | $0.096/GB/month + $0.08/1M reads | Custom |
| **Pinecone Dedicated** | — | $70/month (p1.x1) | $140+ |
| **Weaviate Cloud** | 14-day trial | $25/month | $75-300/month |
| **Qdrant Cloud** | 1GB free | $9/month (2GB) | $65/month (8GB) |
| **Zilliz Cloud** | 1 free cluster | $65/month | Custom |
| **pgvector** | Self-host free | Tính vào compute | Tính vào compute |
| **Chroma** | Self-host free | Tính vào compute | Tính vào compute |
| **Milvus** | Self-host free | Zilliz Cloud pricing | Custom |

---

## 4. Cloud Compute Pricing (GPU)

### AWS EC2 GPU
| Instance | GPU | VRAM | On-Demand/hr | Spot/hr (est.) |
|---|---|---|---|---|
| g4dn.xlarge | T4 (1x) | 16GB | $0.526 | ~$0.16 |
| g4dn.2xlarge | T4 (1x) | 16GB | $0.752 | ~$0.23 |
| g5.xlarge | A10G (1x) | 24GB | $1.006 | ~$0.30 |
| g5.12xlarge | A10G (4x) | 96GB | $5.672 | ~$1.70 |
| p3.2xlarge | V100 (1x) | 16GB | $3.06 | ~$0.92 |
| p4d.24xlarge | A100 (8x) | 320GB | $32.77 | ~$10 |

### GCP GPU VMs
| Machine | GPU | On-Demand/hr |
|---|---|---|
| n1-standard-4 + T4 | T4 | ~$0.65 |
| a2-highgpu-1g | A100 40GB | $3.67 |
| a3-highgpu-8g | H100 (8x) | ~$32 |

### Azure GPU VMs
| VM Size | GPU | On-Demand/hr |
|---|---|---|
| Standard_NC4as_T4_v3 | T4 | $0.526 |
| Standard_NC24ads_A100_v4 | A100 | $3.673 |

---

## 5. AI Coding Tools Pricing

| Tool | Free | Pro | Business | Enterprise |
|---|---|---|---|---|
| **Cursor** | Limited | $20/user/mo | $40/user/mo | Custom |
| **GitHub Copilot** | — | $10/user/mo | $19/user/mo | Custom |
| **Windsurf (Codeium)** | Limited | $15/user/mo | $35/user/mo | Custom |
| **Tabnine** | Limited | $12/user/mo | $23/user/mo | Custom |
| **Amazon Q Developer** | Limited | $19/user/mo | — | Custom |
| **JetBrains AI** | — | $10/user/mo | — | Custom |

---

## 6. MLOps & Monitoring Tools

| Tool | Free | Paid |
|---|---|---|
| **Weights & Biases** | 100GB free | $50/user/mo |
| **MLflow** | Self-host free | — |
| **Datadog** | 14-day trial | ~$15/host/mo + APM |
| **Grafana Cloud** | 10K metrics free | $8+/mo |
| **LangSmith** (LangChain) | Developer free | $39/mo |
| **Helicone** | 10K req/mo free | $20/mo |
| **Langfuse** | Open source free | Cloud: $59/mo |

---

## 7. Serverless Inference Pricing

| Platform | Giá |
|---|---|
| **Replicate** | Theo model (e.g., Llama: ~$0.0035/min A40) |
| **Modal** | $0.000164/GPU-sec (A10G) |
| **Together AI** | Llama 3.1 70B: $0.90/1M tokens |
| **Groq** | Llama 3.1 70B: $0.59/1M tokens (ultra-fast) |
| **Fireworks AI** | Llama 3.1 70B: $0.90/1M tokens |
| **Anyscale** | Custom pricing |

---

## Nguồn Giá Chính Thức
- OpenAI: https://openai.com/pricing
- Anthropic: https://www.anthropic.com/pricing
- Google AI: https://ai.google.dev/pricing
- AWS Bedrock: https://aws.amazon.com/bedrock/pricing/
- Azure OpenAI: https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
- Pinecone: https://www.pinecone.io/pricing/
- GitHub Copilot: https://github.com/features/copilot#pricing
- Cursor: https://www.cursor.com/pricing
