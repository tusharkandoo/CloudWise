"""Generate crisp PNG and vector PDF architecture diagrams for CloudWise."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = Path(__file__).resolve().parent.parent / "docs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Widescreen canvas (18:11.5) for generous breathing room everywhere
W, H = 180, 114
fig, ax = plt.subplots(figsize=(18, 11.4), dpi=200)
fig.patch.set_facecolor("#060B19")
ax.set_facecolor("#060B19")
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

# Subtle decorative grid dots
for gx in range(5, W, 6):
    for gy in range(5, H, 6):
        ax.plot(gx, gy, ".", color="#101B36", markersize=1.4, zorder=0)


def draw_panel(x, y, w, h, title, border, fill="#0A1226", alpha=0.9):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.25,rounding_size=1.8",
        linewidth=1.15, edgecolor=border, facecolor=fill, alpha=alpha,
        linestyle=(0, (4.5, 3.2)), zorder=1,
    )
    ax.add_patch(box)
    ax.text(
        x + 2.2, y + h - 2.0, title,
        color=border, fontsize=8.0, fontweight="bold", va="top", ha="left", zorder=2,
        family="DejaVu Sans",
    )


def draw_badge(x, y, text, bg_color, width=None, height=2.9, fontsize=6.6):
    bw = width if width is not None else max(9.2, len(text) * 1.18 + 2.8)
    patch = FancyBboxPatch(
        (x, y), bw, height,
        boxstyle="round,pad=0.08,rounding_size=0.85",
        linewidth=0, facecolor=bg_color, zorder=5,
    )
    ax.add_patch(patch)
    ax.text(
        x + bw / 2, y + height / 2, text,
        color="#FFFFFF", fontsize=fontsize, fontweight="bold", va="center", ha="center", zorder=6,
        family="DejaVu Sans",
    )
    return bw


def draw_box(
    x, y, w, h, title, body,
    badge=None, badge_pos="top-right", border="#6366F1", fill="#0E1730",
    badge_bg=None, title_size=10.2, body_size=7.4,
):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.2,rounding_size=1.4",
        linewidth=1.55, edgecolor=border, facecolor=fill, zorder=3,
    )
    ax.add_patch(box)

    # Top accent bar inset cleanly inside corners
    ax.plot(
        [x + 1.8, x + w - 1.8], [y + h - 0.12, y + h - 0.12],
        color=border, linewidth=2.4, solid_capstyle="round", zorder=4,
    )

    if badge and badge_pos == "above-title":
        draw_badge(x + 2.0, y + h - 4.4, badge, badge_bg or border, height=2.7, fontsize=6.2)
        title_y = y + h - 6.8
        body_y = y + h - 9.8
    else:
        if badge:
            bw = max(9.8, len(badge) * 1.2 + 3.0)
            draw_badge(x + w - bw - 1.8, y + h - 4.45, badge, badge_bg or border, width=bw, height=3.0, fontsize=6.6)
        title_y = y + h - 3.0
        body_y = y + h - 6.1

    ax.text(
        x + 2.2, title_y, title,
        color="#F8FAFC", fontsize=title_size, fontweight="bold", va="center", ha="left", zorder=5,
        family="DejaVu Sans",
    )
    ax.text(
        x + 2.2, body_y, body,
        color="#CBD5E1", fontsize=body_size, va="top", ha="left", linespacing=1.48, zorder=5,
        family="DejaVu Sans",
    )


def draw_arrow(x1, y1, x2, y2, label="", color="#818CF8", label_offset=(0, 0), ha="center", ls="-", lw=1.65):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=5.8,head_width=3.6",
        color=color, linewidth=lw, linestyle=ls,
        mutation_scale=1.1, zorder=4,
    )
    ax.add_patch(arr)
    if label:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(
            mx, my, label,
            color="#E2E8F0", fontsize=6.7, fontweight="normal", va="center", ha=ha, zorder=7,
            family="DejaVu Sans",
            bbox=dict(boxstyle="round,pad=0.28", facecolor="#091124", edgecolor=color, linewidth=0.75, alpha=0.96),
        )


# ── HEADER ───────────────────────────────────────────────────────────────────
ax.text(
    W / 2, 108.8, "CloudWise — System Architecture & Cloud Deployment Diagram",
    color="#FFFFFF", fontsize=18.5, fontweight="bold", ha="center", va="center", family="DejaVu Sans",
)
ax.text(
    W / 2, 104.7,
    "Problem Statement 2: Service-Model & Cost Advisor   |   Zero-Cost Serverless Stack (Vercel Hobby · Supabase Free · GitHub)",
    color="#94A3B8", fontsize=9.6, ha="center", va="center", family="DejaVu Sans",
)

# ── ROW 1: CLIENT ────────────────────────────────────────────────────────────
draw_box(
    51, 90.0, 78, 10.6,
    "End User / Startup / Evaluator",
    "Desktop, Tablet & Mobile Browser  ·  No Login Required (Public Access)\nInteracts via HTTPS with Dashboard, Forms, Charts & Shareable Links",
    badge="CLIENT", border="#38BDF8", badge_bg="#0284C7", title_size=10.6, body_size=7.6,
)

# ── LEFT COLUMN: SOURCE CONTROL & CI/CD ──────────────────────────────────────
draw_panel(3.5, 42.5, 31.5, 51.0, "SOURCE CONTROL & CI/CD", "#F472B6", fill="#0B1122")

draw_box(
    5.8, 70.0, 26.9, 17.8,
    "GitHub Repository",
    "Public Repo: CloudWise\nSource code, unit tests,\nSQL schema & docs\nDefault branch: main",
    badge="SaaS · FREE", badge_pos="above-title",
    border="#F472B6", badge_bg="#DB2777", title_size=9.5, body_size=7.2,
)

draw_box(
    5.8, 45.2, 26.9, 18.2,
    "Vercel Build & CI/CD",
    "Auto-deploy on git push\nRuns npm install & build\nInjects Git commit SHA\n& production env vars",
    badge="PaaS · HOBBY", badge_pos="above-title",
    border="#E879F9", badge_bg="#A21CAF", title_size=9.5, body_size=7.2,
)

draw_arrow(19.25, 69.7, 19.25, 63.8, "Push Webhook", color="#F472B6", label_offset=(0, 0), lw=1.5)

# ── CENTER: FRONTEND LAYER ───────────────────────────────────────────────────
draw_panel(39.0, 67.5, 102.0, 18.0, "FRONTEND LAYER  ·  VERCEL HOBBY", "#818CF8", fill="#0B1227")

draw_box(
    41.5, 69.7, 97.0, 11.4,
    "Next.js Web App  (React · TypeScript · Tailwind CSS · Recharts)",
    "Overview KPIs  ·  Workload Input & Templates  ·  Architecture Advisor  ·  5-Option Cost Comparator & Break-Even\n24-Hour Auto-Scaling Simulator  ·  Saved Scenarios & Compare  ·  jsPDF Report Export  ·  Shareable /scenario/[id]",
    badge="PaaS", border="#6366F1", badge_bg="#4F46E5", title_size=10.1, body_size=7.3,
)

# Client -> Frontend
draw_arrow(90.0, 89.7, 90.0, 81.5, "HTTPS / TLS", color="#38BDF8", label_offset=(10.5, 0.2), lw=1.75)

# ── CENTER: BACKEND LAYER ────────────────────────────────────────────────────
draw_panel(39.0, 26.5, 102.0, 36.8, "BACKEND LAYER  ·  VERCEL SERVERLESS", "#A78BFA", fill="#0B1227")

draw_box(
    41.5, 48.0, 97.0, 10.8,
    "REST API Route Handlers  (Stateless TypeScript · Node.js)",
    "GET /health (status, roll_no, problem: 2, commit)   ·   POST /api/estimate   ·   POST /api/parse-workload\nGET / POST /api/scenarios   ·   GET / DELETE /api/scenarios/[id]   ·   Env: ROLL_NUMBER, VERCEL_GIT_COMMIT_SHA",
    badge="PaaS / FaaS", border="#8B5CF6", badge_bg="#7C3AED", title_size=9.9, body_size=7.2,
)

# Frontend -> Backend
draw_arrow(90.0, 69.4, 90.0, 59.2, "REST JSON API Calls", color="#818CF8", label_offset=(13.5, 0.2), lw=1.75)

# 4 Core Engine Boxes inside Backend Layer
engines = [
    (
        41.5,
        "Validation",
        "validation.ts\nType, range & 24-hr\ncurve checks\n(HTTP 400 on error)",
        "#38BDF8",
    ),
    (
        66.2,
        "Advisor Engine",
        "recommendation\nEngine.ts\nIaaS / PaaS / SaaS\n& Deployment rules",
        "#10B981",
    ),
    (
        90.9,
        "Cost Engine",
        "costEngine.ts\n720-hr 5-option,\nMixed IaaS & 60-mo\nBreak-Even analysis",
        "#10B981",
    ),
    (
        115.6,
        "Scaling Engine",
        "scalingEngine.ts\n70% target, min 1,\n1-hr scale-up delay\n& SLA breach count",
        "#10B981",
    ),
]
for ex, etitle, ebody, ecolor in engines:
    draw_box(
        ex, 30.8, 22.9, 13.8,
        etitle, ebody,
        badge=None, border=ecolor, fill="#0D1830", title_size=9.0, body_size=7.0,
    )
    draw_arrow(ex + 11.45, 47.7, ex + 11.45, 44.95, "", color=ecolor, lw=1.45)

# Central config pill bar below engines
cfg_patch = FancyBboxPatch(
    (41.5, 27.65), 97.0, 2.05,
    boxstyle="round,pad=0.05,rounding_size=0.6",
    linewidth=0.9, edgecolor="#334155", facecolor="#111C38", zorder=3,
)
ax.add_patch(cfg_patch)
ax.text(
    90.0, 28.67,
    "Single Source of Truth:  src/config/cloudConfig.ts   ·   ABES Cloud Rate Card   ·   70% Utilization   ·   720 hrs/mo   ·   1-hr Scale-Up Delay",
    color="#93C5FD", fontsize=6.9, fontweight="bold", ha="center", va="center", zorder=4, family="DejaVu Sans",
)

# ── RIGHT COLUMN: OPTIONAL EXTERNAL AI ────────────────────────────────────────
draw_panel(145.0, 35.5, 31.5, 36.5, "OPTIONAL EXTERNAL AI", "#FBBF24", fill="#0B1122")

draw_box(
    147.3, 50.0, 26.9, 17.5,
    "Hugging Face API",
    "Mistral-7B-Instruct-v0.2\nNatural-language workload\nextraction (optional key:\nHUGGINGFACE_API_KEY)",
    badge="OPTIONAL API", badge_pos="above-title",
    border="#F59E0B", badge_bg="#D97706", title_size=9.4, body_size=7.1,
)

draw_box(
    147.3, 37.6, 26.9, 10.2,
    "Local NLP Fallback",
    "aiWorkloadParser.ts\nAlways active · 100% free",
    badge=None, border="#10B981", fill="#0D1E26", title_size=8.6, body_size=7.0,
)

# Backend <-> Optional AI arrows
draw_arrow(138.8, 54.4, 147.0, 56.4, "Opt. AI", color="#F59E0B", label_offset=(0, 3.0), ls="--", lw=1.45)
draw_arrow(138.8, 51.4, 147.0, 42.8, "Fallback", color="#10B981", label_offset=(0.8, -3.2), lw=1.45)

# Vercel CI/CD -> Frontend & Backend deploy arrows
draw_arrow(33.0, 57.0, 41.2, 74.0, "Deploy", color="#E879F9", label_offset=(-2.2, 2.0), ls="--", lw=1.45)
draw_arrow(33.0, 51.8, 41.2, 52.8, "Env / SHA", color="#E879F9", label_offset=(0, -3.2), ls="--", lw=1.45)

# ── ROW 4: DATABASE LAYER ────────────────────────────────────────────────────
draw_panel(39.0, 6.8, 102.0, 15.8, "DATABASE LAYER  ·  MANAGED CLOUD PERSISTENCE", "#34D399", fill="#09181D")

draw_box(
    41.5, 8.7, 97.0, 9.8,
    "Supabase PostgreSQL  (Free Tier  ·  @supabase/supabase-js)",
    "Table: public.scenarios  (id UUID PK, scenario_name TEXT, workload_inputs JSONB, recommendation JSONB,\ncost_breakdown JSONB, scaling_results JSONB, created_at TIMESTAMPTZ)  ·  Row Level Security Enabled",
    badge="DBaaS / PaaS", border="#10B981", badge_bg="#059669", title_size=10.0, body_size=7.2,
)

# Backend -> Database
draw_arrow(90.0, 26.3, 90.0, 18.85, "Supabase JS Client (HTTPS / TLS · Anon Key)", color="#10B981", label_offset=(23.5, 0.2), lw=1.75)

# ── LEGEND & FOOTER ──────────────────────────────────────────────────────────
ax.plot([5.5, 10.5], [3.2, 3.2], color="#818CF8", linestyle="-", linewidth=2.0)
ax.text(11.6, 3.2, "Solid Arrow: Active runtime request / data flow", color="#94A3B8", fontsize=7.2, va="center", ha="left", family="DejaVu Sans")

ax.plot([53.5, 58.5], [3.2, 3.2], color="#F59E0B", linestyle="--", linewidth=2.0)
ax.text(59.6, 3.2, "Dashed Arrow: CI/CD deploy or optional API call", color="#94A3B8", fontsize=7.2, va="center", ha="left", family="DejaVu Sans")

ax.text(
    W - 5.5, 3.2,
    "CloudWise · Problem 2 · Zero Paid Services · Next.js, TypeScript, Tailwind CSS, Recharts & Supabase",
    color="#64748B", fontsize=7.0, va="center", ha="right", family="DejaVu Sans",
)

png_path = OUT_DIR / "architecture-diagram.png"
pdf_path = OUT_DIR / "architecture-diagram.pdf"
fig.savefig(png_path, dpi=200, facecolor="#060B19", bbox_inches="tight", pad_inches=0.22)
fig.savefig(pdf_path, facecolor="#060B19", bbox_inches="tight", pad_inches=0.22)
plt.close(fig)

print(f"Saved: {png_path} ({png_path.stat().st_size:,} bytes)")
print(f"Saved: {pdf_path} ({pdf_path.stat().st_size:,} bytes)")
