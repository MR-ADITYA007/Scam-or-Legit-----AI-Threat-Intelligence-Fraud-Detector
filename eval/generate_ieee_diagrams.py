import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_ieee_architecture_diagram():
    artifact_dir = r"C:\Users\Adity\.gemini\antigravity\brain\5be458e5-bb50-4d3c-b4b2-40755c64f1df"
    os.makedirs(artifact_dir, exist_ok=True)
    out_path = os.path.join(artifact_dir, "fig1_ieee_system_architecture.png")

    fig, ax = plt.subplots(figsize=(10, 5.2), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    def draw_box(x, y, w, h, title, body, fc="#f8fafc", ec="#1e293b", title_fc="#1e1b4b"):
        box = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.08,rounding_size=0.12",
            facecolor=fc, edgecolor=ec, linewidth=1.4
        )
        ax.add_patch(box)
        ax.text(x + w/2, y + h - 0.25, title, ha="center", va="center",
                fontsize=9.5, fontweight="bold", color=title_fc, fontfamily="serif")
        ax.text(x + w/2, y + (h - 0.35)/2, body, ha="center", va="center",
                fontsize=8.0, color="#334155", fontfamily="serif", linespacing=1.35)

    def arrow(x1, y1, x2, y2, label=""):
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="-|>,head_width=0.22,head_length=0.35", lw=1.4, color="#334155")
        )
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 0.14, label, ha="center", va="center",
                    fontsize=7.5, style="italic", color="#475569", fontfamily="serif")

    # Input Layer
    draw_box(0.3, 2.0, 1.7, 1.3, "1. User Input",
             "SMS / Email / URL\nor Screenshot\n(Tesseract OCR)", fc="#eef2ff", ec="#4f46e5")

    # Parallel Layer 1 & 2
    draw_box(2.6, 3.25, 2.3, 1.5, "2a. Deterministic Engine",
             "• URL & Domain Entropy\n• Homoglyph / Regex Rules\n• Authoritative Score (0–100)\n• Extracted Indicators",
             fc="#f0fdf4", ec="#059669", title_fc="#065f46")

    draw_box(2.6, 0.55, 2.3, 1.5, "2b. Hybrid Vector RAG",
             "• ChromaDB Persistent Store\n• 19 Threat + Legit Patterns\n• Top-K Retrieval (k=3)\n• FTC / FBI IC3 / CERT-In",
             fc="#ecfeff", ec="#0891b2", title_fc="#155e75")

    # Prompt Assembly
    draw_box(5.5, 1.85, 2.0, 1.6, "3. P4 Prompt Builder",
             "• Analyst Role Persona\n• CoT Semantic Schema\n• Anti-Injection Guardrail\n• Triple-Quote Delimiters",
             fc="#fefce8", ec="#ca8a04", title_fc="#854d0e")

    # LLM + Output Validation
    draw_box(8.0, 3.2, 1.75, 1.5, "4. Gemini Flash LLM",
             "• Temp = 0.1\n• JSON Mime Type\n• Semantic Score\n• Red Flags + Steps",
             fc="#eef2ff", ec="#4f46e5", title_fc="#1e1b4b")

    draw_box(8.0, 0.55, 1.75, 1.6, "5. Hybrid Validator",
             "• JSON Schema Check\n• max(V2, Semantic)\n• Threshold Θ ≥ 60\n• 503/429 Fallback",
             fc="#fff1f2", ec="#e11d48", title_fc="#881337")

    # Arrows
    arrow(2.08, 2.85, 2.52, 3.85, "raw text")
    arrow(2.08, 2.45, 2.52, 1.45, "query")
    arrow(4.98, 3.85, 5.42, 2.95, "risk context")
    arrow(4.98, 1.45, 5.42, 2.35, "top-k RAG")
    arrow(7.58, 2.85, 7.92, 3.85, "prompt")
    arrow(8.88, 3.12, 8.88, 2.23, "JSON")
    # Fallback / authoritative bypass
    ax.annotate(
        "", xy=(7.92, 1.35), xytext=(4.98, 3.35),
        arrowprops=dict(arrowstyle="-|>,head_width=0.2,head_length=0.3", lw=1.1, ls="--", color="#64748b", connectionstyle="arc3,rad=-0.22")
    )
    ax.text(6.45, 4.35, "Authoritative Baseline / Fallback Path", ha="center", va="center",
            fontsize=7.5, style="italic", color="#475569", fontfamily="serif",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#cbd5e1", lw=0.8))

    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    plt.close()
    print(f"Saved architecture figure to {out_path}")

if __name__ == "__main__":
    generate_ieee_architecture_diagram()
