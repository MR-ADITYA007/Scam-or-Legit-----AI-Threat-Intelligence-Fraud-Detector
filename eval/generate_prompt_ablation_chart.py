import os
import json
import matplotlib.pyplot as plt
import numpy as np

def generate_prompt_ablation_chart():
    results_path = os.path.join(os.path.dirname(__file__), "prompt_ablation_results.json")
    with open(results_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    summary = data["summary"]
    versions = ["P1", "P2", "P3", "P4"]
    labels = [
        "P1\n(Zero-Shot)",
        "P2\n(Role + Rules)",
        "P3\n(RAG Few-Shot)",
        "P4 (Final)\n(CoT + JSON)"
    ]

    acc = [summary[v]["accuracy_pct"] for v in versions]
    fmt = [summary[v]["format_compliance_pct"] for v in versions]
    halluc = [summary[v]["hallucination_pct"] for v in versions]
    rel_pct = [summary[v]["relevance_avg"] / 5.0 * 100.0 for v in versions]

    artifact_dir = r"C:\Users\Adity\.gemini\antigravity\brain\5be458e5-bb50-4d3c-b4b2-40755c64f1df"
    os.makedirs(artifact_dir, exist_ok=True)
    out_path = os.path.join(artifact_dir, "fig3_ieee_prompt_ablation.png")

    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=300)

    x = np.arange(len(versions))
    width = 0.2

    b1 = ax.bar(x - 1.5*width, acc, width, label="Classification Accuracy (%)", color="#4f46e5", edgecolor="#1e1b4b")
    b2 = ax.bar(x - 0.5*width, fmt, width, label="Strict JSON Format Compliance (%)", color="#059669", edgecolor="#064e3b")
    b3 = ax.bar(x + 0.5*width, rel_pct, width, label="Evidence Relevance Score (% of 5.0)", color="#0891b2", edgecolor="#164e63")
    b4 = ax.bar(x + 1.5*width, halluc, width, label="Hallucination / False-Claim Rate (%)", color="#e11d48", edgecolor="#881337")

    ax.set_ylabel("Percentage (%)", fontsize=10.5, fontweight="bold", fontfamily="serif")
    ax.set_title("Empirical Ablation Across Prompt Engineering Iterations (P1–P4, N=20 Stratified)", fontsize=11.5, fontweight="bold", fontfamily="serif", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.5, fontweight="bold", fontfamily="serif")
    ax.set_ylim(0, 114)
    ax.legend(loc="upper left", ncol=2, frameon=True, fontsize=8.5)

    for bars in [b1, b2, b3, b4]:
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2, h + 1.5, f"{h:.0f}%", ha="center", va="bottom", fontsize=7.5, fontweight="bold", fontfamily="serif")

    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()
    print(f"Generated {out_path}")

if __name__ == "__main__":
    generate_prompt_ablation_chart()
