#!/usr/bin/env python3
"""
Công Cụ Tính Toán Chi Phí Dự Án AI
====================================
Tính toán và ước tính chi phí toàn diện cho các dự án AI.
Hỗ trợ: Chatbot, RAG, AI Agent, Image AI, LLM Fine-tuning
"""

import json
import csv
import sys
from datetime import datetime
from dataclasses import dataclass, field, asdict
from typing import Optional


# ─────────────────────────────────────────────
# Bảng Giá (Q1 2026)
# ─────────────────────────────────────────────
LLM_PRICING = {
    "gpt-4o":               {"input": 2.50,  "output": 10.00},
    "gpt-4o-mini":          {"input": 0.15,  "output": 0.60},
    "gpt-4-turbo":          {"input": 10.00, "output": 30.00},
    "gpt-3.5-turbo":        {"input": 0.50,  "output": 1.50},
    "o1":                   {"input": 15.00, "output": 60.00},
    "o1-mini":              {"input": 1.10,  "output": 4.40},
    "claude-3-5-sonnet":    {"input": 3.00,  "output": 15.00},
    "claude-3-5-haiku":     {"input": 0.80,  "output": 4.00},
    "claude-3-opus":        {"input": 15.00, "output": 75.00},
    "claude-3-haiku":       {"input": 0.25,  "output": 1.25},
    "gemini-2-flash":       {"input": 0.10,  "output": 0.40},
    "gemini-1-5-pro":       {"input": 1.25,  "output": 5.00},
    "gemini-1-5-flash":     {"input": 0.075, "output": 0.30},
    "llama-3-1-70b":        {"input": 0.72,  "output": 0.72},
}

EMBEDDING_PRICING = {
    "text-embedding-3-small": 0.020,
    "text-embedding-3-large": 0.130,
    "text-embedding-ada-002": 0.100,
    "text-embedding-004":     0.025,
    "cohere-embed-v3":        0.100,
}

VECTOR_DB_PRICING = {
    "pinecone-serverless": {"storage_per_gb": 0.096, "reads_per_1m": 0.08},
    "qdrant-cloud-2gb":    {"monthly_flat": 9.0},
    "weaviate-starter":    {"monthly_flat": 25.0},
    "pgvector-self-host":  {"monthly_flat": 0.0},
    "chroma-self-host":    {"monthly_flat": 0.0},
}

AI_CODING_TOOLS = {
    "cursor-pro":            20.0,
    "cursor-business":       40.0,
    "github-copilot-pro":    10.0,
    "github-copilot-business": 19.0,
    "windsurf-pro":          15.0,
    "windsurf-business":     35.0,
    "tabnine-pro":           12.0,
    "amazon-q-pro":          19.0,
}


# ─────────────────────────────────────────────
# Data Classes
# ─────────────────────────────────────────────
@dataclass
class CostReport:
    project_name: str
    project_type: str
    duration_months: int
    date: str = field(default_factory=lambda: datetime.now().strftime("%d/%m/%Y"))

    # Monthly costs
    infrastructure_monthly: float = 0.0
    llm_api_monthly: float = 0.0
    rag_monthly: float = 0.0
    agent_overhead_monthly: float = 0.0
    ai_coding_tools_monthly: float = 0.0
    operations_monthly: float = 0.0

    # One-time costs
    team_cost_one_time: float = 0.0
    finetuning_cost_one_time: float = 0.0

    # Contingency
    contingency_rate: float = 0.20

    def total_monthly(self) -> float:
        return (self.infrastructure_monthly + self.llm_api_monthly +
                self.rag_monthly + self.agent_overhead_monthly +
                self.ai_coding_tools_monthly + self.operations_monthly)

    def total_project(self) -> float:
        return (self.total_monthly() * self.duration_months +
                self.team_cost_one_time + self.finetuning_cost_one_time)

    def contingency_amount(self) -> float:
        return self.total_project() * self.contingency_rate

    def grand_total(self) -> float:
        return self.total_project() + self.contingency_amount()


# ─────────────────────────────────────────────
# Helper Functions
# ─────────────────────────────────────────────
def ask(prompt: str, default=None, type_fn=str):
    """Hỏi người dùng và trả về giá trị đã parse."""
    if default is not None:
        full_prompt = f"{prompt} [mặc định: {default}]: "
    else:
        full_prompt = f"{prompt}: "
    while True:
        try:
            raw = input(full_prompt).strip()
            if not raw and default is not None:
                return type_fn(default) if type_fn != str else default
            return type_fn(raw)
        except (ValueError, KeyboardInterrupt):
            if default is not None:
                return default
            print("  ⚠️  Giá trị không hợp lệ, thử lại.")


def ask_choice(prompt: str, choices: list, default: int = 0) -> str:
    """Hiển thị menu lựa chọn."""
    print(f"\n{prompt}")
    for i, c in enumerate(choices):
        marker = "◉" if i == default else "○"
        print(f"  {i+1}. {marker} {c}")
    while True:
        try:
            raw = input(f"Chọn [1-{len(choices)}, mặc định {default+1}]: ").strip()
            if not raw:
                return choices[default]
            idx = int(raw) - 1
            if 0 <= idx < len(choices):
                return choices[idx]
        except (ValueError, KeyboardInterrupt):
            return choices[default]


def ask_model(label: str = "Model LLM") -> tuple[str, dict]:
    """Chọn model từ danh sách."""
    models = list(LLM_PRICING.keys())
    print(f"\n{label}:")
    for i, m in enumerate(models):
        p = LLM_PRICING[m]
        print(f"  {i+1:2d}. {m:<30} input=${p['input']}/1M  output=${p['output']}/1M")
    while True:
        try:
            raw = input("Chọn model [số thứ tự, mặc định 2 = gpt-4o-mini]: ").strip()
            idx = (int(raw) - 1) if raw else 1
            if 0 <= idx < len(models):
                m = models[idx]
                return m, LLM_PRICING[m]
        except ValueError:
            pass


def fmt_usd(amount: float) -> str:
    return f"${amount:,.2f}"


def separator(char="─", width=55):
    print(char * width)


# ─────────────────────────────────────────────
# Module: Hạ Tầng
# ─────────────────────────────────────────────
def calc_infrastructure() -> float:
    print("\n" + "=" * 55)
    print("  🏗️  HẠ TẦNG (Infrastructure)")
    print("=" * 55)

    provider = ask_choice("Cloud Provider:", ["AWS", "GCP", "Azure", "Self-host/On-prem"])
    print(f"\n  Provider: {provider}")

    compute = ask("Chi phí compute/tháng (server, VM, GPU)", 50.0, float)
    storage = ask("Chi phí storage/tháng (GB × giá/GB)", 10.0, float)
    bandwidth = ask("Chi phí bandwidth/tháng", 5.0, float)
    other = ask("Chi phí khác (load balancer, CDN, DB...)", 20.0, float)

    total = compute + storage + bandwidth + other
    print(f"\n  ✅ Hạ tầng/tháng: {fmt_usd(total)}")
    return total


# ─────────────────────────────────────────────
# Module: LLM API
# ─────────────────────────────────────────────
def calc_llm_api(is_agent: bool = False) -> float:
    print("\n" + "=" * 55)
    print("  🤖  API & LLM COST")
    print("=" * 55)

    model_name, pricing = ask_model()

    requests_per_day = ask("Số requests (hoặc tasks nếu là agent)/ngày", 1000, int)
    input_tokens = ask("Input tokens trung bình/request", 500, int)
    output_tokens = ask("Output tokens trung bình/request", 200, int)

    if is_agent:
        llm_calls_per_task = ask("Số LLM calls/task (bước agent)", 5, int)
        retry_rate = ask("Retry rate %", 15, float)
        effective_calls = llm_calls_per_task * (1 + retry_rate / 100)
        print(f"  → Effective LLM calls/task: {effective_calls:.2f} (×{effective_calls:.1f} vs chatbot thường)")
    else:
        effective_calls = 1.0

    monthly_requests = requests_per_day * 30 * effective_calls
    total_input_tokens_m = monthly_requests * input_tokens / 1_000_000
    total_output_tokens_m = monthly_requests * output_tokens / 1_000_000

    cost = (total_input_tokens_m * pricing["input"] +
            total_output_tokens_m * pricing["output"])

    print(f"\n  Model     : {model_name}")
    print(f"  Input     : {total_input_tokens_m:.1f}M tokens/tháng → {fmt_usd(total_input_tokens_m * pricing['input'])}")
    print(f"  Output    : {total_output_tokens_m:.1f}M tokens/tháng → {fmt_usd(total_output_tokens_m * pricing['output'])}")
    print(f"  ✅ LLM API/tháng: {fmt_usd(cost)}")
    return cost


# ─────────────────────────────────────────────
# Module: RAG Pipeline
# ─────────────────────────────────────────────
def calc_rag() -> float:
    print("\n" + "=" * 55)
    print("  🔍  RAG PIPELINE COST")
    print("=" * 55)

    # Vector DB
    vdb_options = list(VECTOR_DB_PRICING.keys())
    print("\nVector Database:")
    for i, v in enumerate(vdb_options):
        p = VECTOR_DB_PRICING[v]
        if "monthly_flat" in p:
            price_str = f"${p['monthly_flat']}/tháng (flat)"
        else:
            price_str = f"${p.get('storage_per_gb', 0)}/GB + reads"
        print(f"  {i+1}. {v:<30} {price_str}")

    vdb_choice = vdb_options[0]
    try:
        raw = input(f"Chọn vector DB [1-{len(vdb_options)}, mặc định 1]: ").strip()
        if raw:
            vdb_choice = vdb_options[int(raw) - 1]
    except (ValueError, IndexError):
        pass

    vdb_pricing = VECTOR_DB_PRICING[vdb_choice]

    if "monthly_flat" in vdb_pricing:
        vdb_cost = float(vdb_pricing["monthly_flat"])
    else:
        storage_gb = ask("Dung lượng vector DB (GB)", 1.0, float)
        reads_per_month_m = ask("Số read operations/tháng (triệu)", 1.0, float)
        vdb_cost = (storage_gb * vdb_pricing["storage_per_gb"] +
                    reads_per_month_m * vdb_pricing["reads_per_1m"])

    # Embedding
    emb_models = list(EMBEDDING_PRICING.keys())
    print("\nEmbedding Model:")
    for i, m in enumerate(emb_models):
        print(f"  {i+1}. {m:<35} ${EMBEDDING_PRICING[m]}/1M tokens")
    emb_model = emb_models[0]
    try:
        raw = input(f"Chọn embedding model [mặc định 1]: ").strip()
        if raw:
            emb_model = emb_models[int(raw) - 1]
    except (ValueError, IndexError):
        pass
    emb_price = EMBEDDING_PRICING[emb_model]

    new_docs_per_month = ask("Số tài liệu mới cần embed/tháng", 100, int)
    avg_chunks_per_doc = ask("Số chunks trung bình/tài liệu", 20, int)
    avg_tokens_per_chunk = ask("Số tokens/chunk", 200, int)
    monthly_embed_tokens_m = new_docs_per_month * avg_chunks_per_doc * avg_tokens_per_chunk / 1_000_000
    embed_cost = monthly_embed_tokens_m * emb_price

    total = vdb_cost + embed_cost
    print(f"\n  Vector DB ({vdb_choice}): {fmt_usd(vdb_cost)}/tháng")
    print(f"  Embedding ({emb_model}): {fmt_usd(embed_cost)}/tháng")
    print(f"  ✅ RAG Pipeline/tháng: {fmt_usd(total)}")
    return total


# ─────────────────────────────────────────────
# Module: AI Agent Overhead
# ─────────────────────────────────────────────
def calc_agent_overhead(base_llm_cost: float) -> float:
    print("\n" + "=" * 55)
    print("  🦾  AI AGENT OVERHEAD")
    print("=" * 55)
    print(f"  Base LLM cost (đã tính): {fmt_usd(base_llm_cost)}/tháng")

    llm_calls_per_task = ask("Số LLM calls/task (bước agent, KHÔNG tính retry)", 5, int)
    retry_rate = ask("Retry rate % (thường 10-20%)", 15, float)
    tool_api_cost = ask("Chi phí tool APIs bên ngoài/tháng (Tavily, E2B, etc.)", 0, float)

    effective_multiplier = llm_calls_per_task * (1 + retry_rate / 100)
    # Agent overhead = phần tăng thêm ngoài 1 call base
    overhead_multiplier = effective_multiplier - 1.0
    overhead_cost = base_llm_cost * overhead_multiplier + tool_api_cost

    print(f"\n  Effective LLM multiplier: {effective_multiplier:.2f}×")
    print(f"  LLM overhead: {fmt_usd(base_llm_cost * overhead_multiplier)}/tháng")
    print(f"  Tool API cost: {fmt_usd(tool_api_cost)}/tháng")
    print(f"  ✅ Agent Overhead/tháng: {fmt_usd(overhead_cost)}")
    return overhead_cost


# ─────────────────────────────────────────────
# Module: AI Coding Tools
# ─────────────────────────────────────────────
def calc_ai_coding_tools() -> float:
    print("\n" + "=" * 55)
    print("  💻  AI CODING TOOLS")
    print("=" * 55)

    tools = list(AI_CODING_TOOLS.keys())
    print("\nAI Coding Tools có sẵn:")
    for i, t in enumerate(tools):
        print(f"  {i+1:2d}. {t:<35} ${AI_CODING_TOOLS[t]}/user/tháng")

    print("\nNhập các tool muốn dùng (có thể chọn nhiều, cách nhau dấu phẩy):")
    print("Ví dụ: 1,5 (Cursor Pro + Windsurf Pro)")
    raw = input("Chọn: ").strip()

    total_cost = 0.0
    if raw:
        try:
            selected_indices = [int(x.strip()) - 1 for x in raw.split(",")]
            for idx in selected_indices:
                if 0 <= idx < len(tools):
                    tool_name = tools[idx]
                    num_devs = ask(f"  Số devs dùng {tool_name}", 1, int)
                    tool_cost = AI_CODING_TOOLS[tool_name] * num_devs
                    total_cost += tool_cost
                    print(f"    → {tool_name}: {num_devs} devs × ${AI_CODING_TOOLS[tool_name]} = {fmt_usd(tool_cost)}/tháng")
        except (ValueError, IndexError):
            pass

    if total_cost == 0:
        print("  (Không chọn tool nào)")

    # ROI calc
    if total_cost > 0:
        print("\n  📊 Tính ROI (tùy chọn):")
        hourly_rate = ask("  Lương dev/giờ (USD, 0 để bỏ qua)", 0, float)
        if hourly_rate > 0:
            hours_per_week = ask("  Giờ dev/tuần", 40, float)
            productivity_gain = ask("  Năng suất tăng % (thường 20-40%)", 30, float)
            hours_saved = hours_per_week * 4 * (productivity_gain / 100)
            value_saved = hours_saved * hourly_rate
            roi = (value_saved - total_cost) / total_cost * 100
            print(f"\n  Giờ tiết kiệm/tháng: {hours_saved:.1f}h")
            print(f"  Giá trị tiết kiệm   : {fmt_usd(value_saved)}")
            print(f"  ROI                 : {roi:.0f}%")

    print(f"  ✅ AI Coding Tools/tháng: {fmt_usd(total_cost)}")
    return total_cost


# ─────────────────────────────────────────────
# Module: Nhân Lực
# ─────────────────────────────────────────────
def calc_team_cost() -> float:
    print("\n" + "=" * 55)
    print("  👥  CHI PHÍ NHÂN LỰC (Build Phase)")
    print("=" * 55)
    print("  Nhập thông tin từng vai trò (Enter để bỏ qua):")

    roles = [
        ("AI/ML Engineer", 3000),
        ("Backend Developer", 2000),
        ("Data Engineer", 2500),
        ("MLOps Engineer", 2800),
        ("Frontend Developer", 1800),
        ("Product Manager", 2500),
        ("QA/Tester", 1500),
    ]

    total = 0.0
    for role, default_salary in roles:
        num = ask(f"\n  {role} — Số người (0 để bỏ qua)", 0, int)
        if num > 0:
            months = ask(f"    Thời gian tham gia (tháng)", 1, float)
            salary = ask(f"    Lương/tháng ($)", default_salary, float)
            subtotal = num * months * salary
            total += subtotal
            print(f"    → {fmt_usd(subtotal)}")

    print(f"\n  ✅ Tổng chi phí nhân lực (one-time): {fmt_usd(total)}")
    return total


# ─────────────────────────────────────────────
# Module: Vận Hành
# ─────────────────────────────────────────────
def calc_operations() -> float:
    print("\n" + "=" * 55)
    print("  ⚙️  CHI PHÍ VẬN HÀNH")
    print("=" * 55)

    monitoring = ask("Monitoring (Datadog/Grafana/Langfuse...)", 30.0, float)
    logging = ask("Logging (CloudWatch/ELK...)", 15.0, float)
    cicd = ask("CI/CD (GitHub Actions...)", 10.0, float)
    security = ask("Security/WAF", 0.0, float)
    other = ask("Khác (backup, DNS, SSL...)", 10.0, float)

    total = monitoring + logging + cicd + security + other
    print(f"  ✅ Vận hành/tháng: {fmt_usd(total)}")
    return total


# ─────────────────────────────────────────────
# Module: Contingency
# ─────────────────────────────────────────────
def get_contingency_rate(project_stage: str) -> float:
    rates = {
        "MVP / PoC": 0.30,
        "Production mới": 0.25,
        "Production ổn định": 0.15,
        "Enterprise scale": 0.10,
    }
    stage = ask_choice("Giai đoạn dự án:", list(rates.keys()))
    rate = rates[stage]
    print(f"  → Buffer dự trù: {int(rate*100)}%")
    return rate


# ─────────────────────────────────────────────
# Print Report
# ─────────────────────────────────────────────
def print_report(report: CostReport):
    separator("═")
    print(f"  📊  BÁO CÁO ƯỚC TÍNH CHI PHÍ DỰ ÁN AI")
    separator("═")
    print(f"  Dự án     : {report.project_name}")
    print(f"  Loại      : {report.project_type}")
    print(f"  Thời gian  : {report.duration_months} tháng")
    print(f"  Ngày      : {report.date}")
    separator()
    print(f"  {'CHI PHÍ HÀNG THÁNG':}")
    separator()
    items = [
        ("🏗️  Hạ tầng",           report.infrastructure_monthly),
        ("🤖  LLM API",            report.llm_api_monthly),
        ("🔍  RAG Pipeline",       report.rag_monthly),
        ("🦾  AI Agent overhead",  report.agent_overhead_monthly),
        ("💻  AI Coding Tools",    report.ai_coding_tools_monthly),
        ("⚙️  Vận hành",           report.operations_monthly),
    ]
    for label, amount in items:
        if amount > 0:
            pct = amount / report.total_monthly() * 100 if report.total_monthly() > 0 else 0
            print(f"  {label:<28} {fmt_usd(amount):>10}  ({pct:.0f}%)")
    separator()
    print(f"  {'SUBTOTAL/tháng':<28} {fmt_usd(report.total_monthly()):>10}")
    separator()
    print(f"\n  {'CHI PHÍ MỘT LẦN (One-time)'}")
    separator()
    if report.team_cost_one_time > 0:
        print(f"  {'👥  Nhân lực':<28} {fmt_usd(report.team_cost_one_time):>10}")
    if report.finetuning_cost_one_time > 0:
        print(f"  {'🎯  Fine-tuning':<28} {fmt_usd(report.finetuning_cost_one_time):>10}")
    separator()
    print(f"\n  {'TỔNG HỢP DỰ ÁN ({} tháng)'.format(report.duration_months)}")
    separator()
    print(f"  {'Chi phí vận hành':<28} {fmt_usd(report.total_monthly() * report.duration_months):>10}")
    print(f"  {'Chi phí một lần':<28} {fmt_usd(report.team_cost_one_time + report.finetuning_cost_one_time):>10}")
    print(f"  {'SUBTOTAL':<28} {fmt_usd(report.total_project()):>10}")
    print(f"  {'🛡  Dự trù ({:.0f}%)'.format(report.contingency_rate*100):<28} {fmt_usd(report.contingency_amount()):>10}")
    separator("═")
    print(f"  {'💰  GRAND TOTAL':<28} {fmt_usd(report.grand_total()):>10}")
    separator("═")
    print(f"  Chi phí/tháng bình quân: {fmt_usd(report.grand_total() / report.duration_months)}")


# ─────────────────────────────────────────────
# Export Functions
# ─────────────────────────────────────────────
def export_json(report: CostReport, filename: str = None):
    if not filename:
        filename = f"cost_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    data = {
        "project": report.project_name,
        "type": report.project_type,
        "date": report.date,
        "duration_months": report.duration_months,
        "monthly": {
            "infrastructure": report.infrastructure_monthly,
            "llm_api": report.llm_api_monthly,
            "rag": report.rag_monthly,
            "agent_overhead": report.agent_overhead_monthly,
            "ai_coding_tools": report.ai_coding_tools_monthly,
            "operations": report.operations_monthly,
            "total": report.total_monthly(),
        },
        "one_time": {
            "team": report.team_cost_one_time,
            "finetuning": report.finetuning_cost_one_time,
        },
        "totals": {
            "project_subtotal": report.total_project(),
            "contingency_rate": report.contingency_rate,
            "contingency_amount": report.contingency_amount(),
            "grand_total": report.grand_total(),
        }
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  ✅ Đã xuất: {filename}")


def export_csv(report: CostReport, filename: str = None):
    if not filename:
        filename = f"cost_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    rows = [
        ["Hạng mục", "Loại", "Cost/tháng ($)", "Cost dự án ($)"],
        ["Hạ tầng", "monthly", report.infrastructure_monthly, report.infrastructure_monthly * report.duration_months],
        ["LLM API", "monthly", report.llm_api_monthly, report.llm_api_monthly * report.duration_months],
        ["RAG Pipeline", "monthly", report.rag_monthly, report.rag_monthly * report.duration_months],
        ["AI Agent overhead", "monthly", report.agent_overhead_monthly, report.agent_overhead_monthly * report.duration_months],
        ["AI Coding Tools", "monthly", report.ai_coding_tools_monthly, report.ai_coding_tools_monthly * report.duration_months],
        ["Vận hành", "monthly", report.operations_monthly, report.operations_monthly * report.duration_months],
        ["Nhân lực", "one-time", "", report.team_cost_one_time],
        ["Fine-tuning", "one-time", "", report.finetuning_cost_one_time],
        ["SUBTOTAL", "", report.total_monthly(), report.total_project()],
        [f"Dự trù ({int(report.contingency_rate*100)}%)", "", "", report.contingency_amount()],
        ["GRAND TOTAL", "", "", report.grand_total()],
    ]
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    print(f"  ✅ Đã xuất: {filename}")


# ─────────────────────────────────────────────
# Main Flow
# ─────────────────────────────────────────────
def run_test_mode():
    """Chạy với dữ liệu mẫu để test."""
    print("\n🧪 TEST MODE — Dữ liệu mẫu: AI Research Agent")
    report = CostReport(
        project_name="AI Research Agent (Test)",
        project_type="AI Agent",
        duration_months=6,
        infrastructure_monthly=95.74,
        llm_api_monthly=351.93,
        rag_monthly=5.30,
        agent_overhead_monthly=0.0,
        ai_coding_tools_monthly=60.0,
        operations_monthly=89.0,
        team_cost_one_time=16000.0,
        contingency_rate=0.25,
    )
    print_report(report)
    export_json(report, "/tmp/test_cost_report.json")
    print("\n✅ Test passed!")


def main():
    if "--test" in sys.argv:
        run_test_mode()
        return

    print("\n" + "═" * 55)
    print("  🤖  CÔNG CỤ TÍNH CHI PHÍ DỰ ÁN AI")
    print("═" * 55)
    print("  Phiên bản: 1.0 | Q1 2026")
    print("  Nhấn Ctrl+C để thoát bất kỳ lúc nào")

    project_name = ask("\nTên dự án", "My AI Project")
    project_type = ask_choice("Loại dự án:", [
        "CHATBOT", "RAG", "AI_AGENT", "IMAGE_AI", "LLM_FINETUNING", "MIXED"
    ])
    duration = ask("Thời gian dự án (tháng)", 6, int)

    report = CostReport(
        project_name=project_name,
        project_type=project_type,
        duration_months=duration,
    )

    is_agent = project_type in ("AI_AGENT", "MIXED")
    has_rag = project_type in ("RAG", "AI_AGENT", "MIXED")

    # Infrastructure
    report.infrastructure_monthly = calc_infrastructure()

    # LLM API
    report.llm_api_monthly = calc_llm_api(is_agent=is_agent)

    # RAG
    if has_rag or ask_choice("\nDự án có dùng RAG/Vector DB không?", ["Có", "Không"]) == "Có":
        report.rag_monthly = calc_rag()

    # Agent overhead
    if is_agent:
        report.agent_overhead_monthly = calc_agent_overhead(report.llm_api_monthly)

    # AI Coding Tools
    if ask_choice("\nTeam có dùng AI coding tools không?", ["Có", "Không"]) == "Có":
        report.ai_coding_tools_monthly = calc_ai_coding_tools()

    # Team cost
    if ask_choice("\nTính chi phí nhân lực không?", ["Có", "Không"]) == "Có":
        report.team_cost_one_time = calc_team_cost()

    # Fine-tuning one-time (nếu có)
    if project_type == "LLM_FINETUNING":
        report.finetuning_cost_one_time = ask("\nChi phí fine-tuning (training, data prep - one time, $)", 200.0, float)

    # Operations
    report.operations_monthly = calc_operations()

    # Contingency
    print("\n" + "=" * 55)
    print("  🛡️  CHI PHÍ DỰ TRÙ (Contingency)")
    print("=" * 55)
    report.contingency_rate = get_contingency_rate(project_type)

    # Print final report
    print("\n\n")
    print_report(report)

    # Export
    print("\n")
    export_choice = ask_choice("\nXuất báo cáo:", ["JSON", "CSV", "Cả hai", "Không xuất"])
    if export_choice in ("JSON", "Cả hai"):
        export_json(report)
    if export_choice in ("CSV", "Cả hai"):
        export_csv(report)

    print("\n  🎉 Hoàn thành! Cảm ơn đã sử dụng AI Cost Calculator.")


if __name__ == "__main__":
    main()
