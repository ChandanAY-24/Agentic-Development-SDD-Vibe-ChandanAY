#!/usr/bin/env python3
"""Generate editorial 2D SVG diagrams for Agentic-SDD-Vibe using the diagram-design system.

Follows the diagram-design editorial specification:
- Cool editorial palette: paper (#f5f5f5), paper-2 (#ececec), ink (#2d3142),
  muted (#4f5d75), soft (#5a6580), accent (#bf4520, <=2 focal nodes), link (#2e5aa8)
- Strict paint order: background -> zones -> arrows -> labels -> nodes
- Orthogonal connectors with r=8 elbows, opaque label masks, no shadows, no 3D slabs
- Accessible SVG contract: role="img", aria-labelledby, <title>, <desc>
- Outputs standalone .svg files (for GitHub Markdown) + gallery.html (editorial viewer)
"""
from __future__ import annotations

import math
import shutil
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FW_DIAGRAMS = ROOT / "docs" / "diagrams"
REPO_DIAGRAMS = ROOT.parent / "docs" / "diagrams"

OBSOLETE_SVGS = (
    "3d-cicd-devops.svg",
    "3d-feature-lifecycle.svg",
    "3d-mission-control-dashboard.svg",
)

# diagram-design semantic tokens (default light editorial skin)
PAPER = "#f5f5f5"
PAPER_2 = "#ececec"
INK = "#2d3142"
MUTED = "#4f5d75"
SOFT = "#5a6580"
RULE = "#d4d6dc"
RULE_SOLID = "#bfc0c0"
ACCENT = "#bf4520"
ACCENT_TINT = "#f3e6e2"
LINK = "#2e5aa8"
LINK_TINT = "#e7edf7"

SANS_FONT = "Geist, Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
MONO_FONT = "'Geist Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SERIF_FONT = "'Instrument Serif', Georgia, 'Times New Roman', serif"


def _rounded_ortho_path(points: list[tuple[int, int]], r: int = 8) -> str:
    """Build an orthogonal SVG path with rounded r=8 elbows."""
    if len(points) < 2:
        return ""
    if len(points) == 2:
        (x1, y1), (x2, y2) = points
        return f"M {x1} {y1} L {x2} {y2}"

    parts = [f"M {points[0][0]} {points[0][1]}"]
    for i in range(1, len(points) - 1):
        px, py = points[i - 1]
        cx, cy = points[i]
        nx, ny = points[i + 1]
        dx1, dy1 = cx - px, cy - py
        dx2, dy2 = nx - cx, ny - cy
        len1 = math.hypot(dx1, dy1)
        len2 = math.hypot(dx2, dy2)
        if len1 == 0 or len2 == 0:
            parts.append(f"L {cx} {cy}")
            continue
        cr = min(r, int(len1 // 2), int(len2 // 2))
        if cr < 2:
            parts.append(f"L {cx} {cy}")
            continue
        ux1, uy1 = dx1 / len1, dy1 / len1
        ux2, uy2 = dx2 / len2, dy2 / len2
        ax, ay = round(cx - ux1 * cr), round(cy - uy1 * cr)
        bx, by = round(cx + ux2 * cr), round(cy + uy2 * cr)
        parts.append(f"L {ax} {ay} Q {cx} {cy} {bx} {by}")
    parts.append(f"L {points[-1][0]} {points[-1][1]}")
    return " ".join(parts)


class DiagramBuilder:
    """Strict paint-order builder: background -> zones -> arrows -> labels -> nodes."""

    def __init__(self, slug: str, title: str, desc: str, width: int = 960, height: int = 440) -> None:
        self.slug = slug
        self.title = title
        self.desc = desc
        self.width = width
        self.height = height
        self.zones: list[str] = []
        self.arrows: list[str] = []
        self.labels: list[str] = []
        self.nodes: list[str] = []
        self.legend_items: list[tuple[str, str]] = []

    def zone(self, x: int, y: int, w: int, h: int, eyebrow: str) -> None:
        self.zones.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" '
            f'fill="{PAPER_2}" fill-opacity="0.55" stroke="{RULE_SOLID}" stroke-width="1" stroke-dasharray="4 3"/>'
        )
        self.zones.append(
            f'<text x="{x + 12}" y="{y + 18}" fill="{SOFT}" font-family="{MONO_FONT}" '
            f'font-size="10" font-weight="600" letter-spacing="0.08em">{escape(eyebrow.upper())}</text>'
        )

    def node(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        tag: str,
        title: str,
        subtitle: str = "",
        treatment: str = "default",
    ) -> None:
        if treatment == "focal":
            fill, stroke, sw = ACCENT_TINT, ACCENT, "1.75"
            tag_fill, tag_text = ACCENT, "#ffffff"
        elif treatment == "external":
            fill, stroke, sw = LINK_TINT, LINK, "1.25"
            tag_fill, tag_text = LINK, "#ffffff"
        elif treatment == "store":
            fill, stroke, sw = PAPER_2, MUTED, "1.25"
            tag_fill, tag_text = MUTED, "#ffffff"
        else:
            fill, stroke, sw = PAPER, INK, "1.25"
            tag_fill, tag_text = INK, "#ffffff"

        dash = ' stroke-dasharray="4 3"' if treatment == "external" else ""
        tag_w = max(36, min(w - 20, len(tag) * 7 + 14))

        parts = [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{PAPER}"/>',
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}/>',
            f'<rect x="{x + 12}" y="{y + 10}" width="{tag_w}" height="14" rx="2" fill="{tag_fill}"/>',
            f'<text x="{x + 12 + tag_w // 2}" y="{y + 20}" text-anchor="middle" fill="{tag_text}" '
            f'font-family="{MONO_FONT}" font-size="9" font-weight="700" letter-spacing="0.06em">{escape(tag.upper())}</text>',
            f'<text x="{x + 12}" y="{y + 42}" fill="{INK}" font-family="{SANS_FONT}" '
            f'font-size="13" font-weight="600">{escape(title)}</text>',
        ]
        if subtitle:
            parts.append(
                f'<text x="{x + 12}" y="{y + 58}" fill="{SOFT}" font-family="{MONO_FONT}" '
                f'font-size="10">{escape(subtitle)}</text>'
            )
        self.nodes.append("\n  ".join(parts))

    def arrow(
        self,
        points: list[tuple[int, int]],
        label: str = "",
        role: str = "muted",
        dashed: bool = False,
        label_pos: tuple[int, int] | None = None,
    ) -> None:
        color = ACCENT if role == "accent" else (LINK if role == "link" else MUTED)
        marker = f"url(#arrow-{role})" if role in ("accent", "link") else "url(#arrow)"
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        d = _rounded_ortho_path(points, r=8)
        self.arrows.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5"{dash} marker-end="{marker}"/>'
        )
        if label:
            if label_pos is None:
                (x1, y1), (x2, y2) = points[0], points[-1]
                lx = (x1 + x2) // 2
                ly = (y1 + y2) // 2 - 12
            else:
                lx, ly = label_pos
            lbl = label.upper()[:14]
            mw = max(32, min(140, len(lbl) * 7 + 12))
            self.labels.append(
                f'<rect x="{lx - mw // 2}" y="{ly - 7}" width="{mw}" height="13" rx="2" fill="{PAPER}"/>\n  '
                f'<text x="{lx}" y="{ly + 3}" text-anchor="middle" fill="{color}" '
                f'font-family="{MONO_FONT}" font-size="9" font-weight="600" letter-spacing="0.05em">{escape(lbl)}</text>'
            )

    def legend(self, items: list[tuple[str, str]]) -> None:
        self.legend_items = items

    def render(self) -> str:
        t_id = f"t-{self.slug}"
        d_id = f"d-{self.slug}"
        lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
            f'role="img" aria-labelledby="{t_id} {d_id}" style="background:{PAPER};max-width:100%;height:auto;">',
            f"  <title id=\"{t_id}\">{escape(self.title)}</title>",
            f"  <desc id=\"{d_id}\">{escape(self.desc)}</desc>",
            "  <defs>",
            f'    <pattern id="dot-grid-{self.slug}" width="16" height="16" patternUnits="userSpaceOnUse">',
            f'      <circle cx="1" cy="1" r="0.8" fill="{RULE_SOLID}" fill-opacity="0.5"/>',
            "    </pattern>",
            f'    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
            f'      <path d="M 1 1 L 9 5 L 1 9 z" fill="{MUTED}"/>',
            "    </marker>",
            f'    <marker id="arrow-accent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
            f'      <path d="M 1 1 L 9 5 L 1 9 z" fill="{ACCENT}"/>',
            "    </marker>",
            f'    <marker id="arrow-link" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
            f'      <path d="M 1 1 L 9 5 L 1 9 z" fill="{LINK}"/>',
            "    </marker>",
            "  </defs>",
            f'  <rect x="0" y="0" width="{self.width}" height="{self.height}" fill="{PAPER}"/>',
            f'  <rect x="0" y="0" width="{self.width}" height="{self.height}" fill="url(#dot-grid-{self.slug})"/>',
            f'  <text x="28" y="34" fill="{INK}" font-family="{SERIF_FONT}" font-size="22" font-weight="400">{escape(self.title)}</text>',
            f'  <text x="28" y="52" fill="{SOFT}" font-family="{MONO_FONT}" font-size="11">{escape(self.desc)}</text>',
            f'  <line x1="28" y1="64" x2="{self.width - 28}" y2="64" stroke="{RULE}" stroke-width="1"/>',
        ]
        for z in self.zones:
            lines.append(f"  {z}")
        for a in self.arrows:
            lines.append(f"  {a}")
        for lbl in self.labels:
            lines.append(f"  {lbl}")
        for n in self.nodes:
            lines.append(f"  {n}")

        if self.legend_items:
            ly = self.height - 28
            lines.append(f'  <line x1="28" y1="{ly - 16}" x2="{self.width - 28}" y2="{ly - 16}" stroke="{RULE}" stroke-width="1"/>')
            lx = 28
            for role, text in self.legend_items:
                c = ACCENT if role == "focal" else (LINK if role == "external" else (MUTED if role == "store" else INK))
                fill = ACCENT_TINT if role == "focal" else (LINK_TINT if role == "external" else (PAPER_2 if role == "store" else PAPER))
                lines.append(f'  <rect x="{lx}" y="{ly - 4}" width="12" height="12" rx="2" fill="{fill}" stroke="{c}" stroke-width="1.25"/>')
                lines.append(f'  <text x="{lx + 18}" y="{ly + 6}" fill="{MUTED}" font-family="{MONO_FONT}" font-size="10">{escape(text)}</text>')
                lx += 24 + len(text) * 6 + 18

        lines.append("</svg>")
        return "\n".join(lines) + "\n"


def _build_pipeline_diagram(
    slug: str,
    title: str,
    desc: str,
    stages: list[tuple[str, str, str, str]],
    zone_label: str = "EXECUTION PIPELINE",
) -> str:
    """Build a crisp horizontal 4-5 node process/pipeline diagram."""
    n = len(stages)
    w = 960
    h = 280
    b = DiagramBuilder(slug, title, desc, width=w, height=h)
    b.zone(28, 80, w - 56, 136, zone_label)

    box_w = 188 if n <= 4 else 156
    gap = ((w - 88) - n * box_w) // max(1, n - 1)
    y = 120
    box_h = 72
    xs: list[int] = []
    for idx, (tag, name, sub, treat) in enumerate(stages):
        x = 44 + idx * (box_w + gap)
        xs.append(x)
        b.node(x, y, box_w, box_h, tag, name, sub, treatment=treat)

    for idx in range(n - 1):
        x1 = xs[idx] + box_w
        x2 = xs[idx + 1]
        mid_y = y + box_h // 2
        role = "accent" if stages[idx + 1][3] == "focal" else "muted"
        b.arrow([(x1, mid_y), (x2, mid_y)], role=role)

    b.legend([("default", "Standard Stage"), ("focal", "Primary Gate / Focus"), ("store", "Durable Artifact")])
    return b.render()


def _build_layered_diagram(
    slug: str,
    title: str,
    desc: str,
    layers: list[tuple[str, str, str, str]],
    zone_label: str = "",
    arrow_labels: list[str] | None = None,
    legend_items: list[tuple[str, str]] | None = None,
) -> str:
    """Build a clean vertical layer-stack diagram with downward flow."""
    n = len(layers)
    w = 920
    row_h = 72
    gap = 32 if arrow_labels else 24
    top_y = 112 if zone_label else 88
    stack_h = n * row_h + (n - 1) * gap
    h = top_y + stack_h + (76 if zone_label else 56)
    b = DiagramBuilder(slug, title, desc, width=w, height=h)

    if zone_label:
        b.zone(130, 80, w - 260, stack_h + 48, zone_label)

    box_w = 540
    x = (w - box_w) // 2
    for idx, (tag, name, sub, treat) in enumerate(layers):
        y = top_y + idx * (row_h + gap)
        b.node(x, y, box_w, row_h, tag, name, sub, treatment=treat)
        if idx < n - 1:
            mid_x = x + box_w // 2
            y1 = y + row_h
            y2 = y1 + gap
            role = "accent" if layers[idx + 1][3] == "focal" else "muted"
            lbl = arrow_labels[idx] if arrow_labels and idx < len(arrow_labels) else ""
            lbl_pos = (mid_x, (y1 + y2) // 2) if lbl else None
            b.arrow([(mid_x, y1), (mid_x, y2)], label=lbl, role=role, label_pos=lbl_pos)

    b.legend(
        legend_items
        or [("default", "Layer"), ("focal", "Core Enforcement"), ("store", "Persistence / Infra")]
    )
    return b.render()


def _build_hub_diagram(
    slug: str,
    title: str,
    desc: str,
    hub: tuple[str, str, str],
    spokes: list[tuple[str, str, str, str]],
) -> str:
    """Build a clean top-down hub-and-spokes architecture diagram (max 5 nodes)."""
    w = 960
    h = 368
    b = DiagramBuilder(slug, title, desc, width=w, height=h)
    b.zone(28, 80, w - 56, 232, "CANONICAL HUB & TARGET ADAPTERS")

    hub_w, hub_h = 280, 72
    hub_x = (w - hub_w) // 2
    hub_y = 108
    b.node(hub_x, hub_y, hub_w, hub_h, hub[0], hub[1], hub[2], treatment="focal")

    n = len(spokes)
    sp_w, sp_h = 196, 72
    gap = ((w - 88) - n * sp_w) // max(1, n - 1)
    sp_y = 224
    for idx, (tag, name, sub, treat) in enumerate(spokes):
        sx = 44 + idx * (sp_w + gap)
        b.node(sx, sp_y, sp_w, sp_h, tag, name, sub, treatment=treat)
        attach_x = hub_x + (hub_w * (idx + 1)) // (n + 1)
        mid_y = hub_y + hub_h + (12 if idx in (0, n - 1) else 26)
        target_x = sx + sp_w // 2
        b.arrow([(attach_x, hub_y + hub_h), (attach_x, mid_y), (target_x, mid_y), (target_x, sp_y)], role="link")

    b.legend([("focal", "Canonical Source"), ("external", "Generated / Synced Target")])
    return b.render()


def generate_all() -> list[Path]:
    FW_DIAGRAMS.mkdir(parents=True, exist_ok=True)
    REPO_DIAGRAMS.mkdir(parents=True, exist_ok=True)

    for obsolete in OBSOLETE_SVGS:
        for base in (FW_DIAGRAMS, REPO_DIAGRAMS):
            p = base / obsolete
            if p.exists():
                p.unlink()

    specs: dict[str, str] = {
        "3d-sdd-vibe-pipeline.svg": _build_pipeline_diagram(
            "sdd-vibe-pipeline",
            "SDD-Vibe 1-in-2 Staged Pipeline",
            "Plan & Task-Tracker -> System Design -> Frontend Prototype -> Backend & TDD -> Release",
            [
                ("PHASE 1", "Plan & Tracker", "/plan-ca-agent · G1", "default"),
                ("PHASE 2", "System Design", "/system-design · G2", "focal"),
                ("STAGE A", "Frontend Demo", "/frontend-design :3k", "default"),
                ("STAGE B", "Backend & TDD", "/backend-design + TDD", "default"),
                ("GATE", "Verify & Ship", "/verify + release", "store"),
            ],
            "STAGED WORKFLOW PIPELINE",
        ),
        "3d-system-architecture.svg": _build_layered_diagram(
            "system-architecture",
            "Tri-Framework System Architecture",
            "Canonical .agents/ core, runtime IDE adapters, and Mission Control governance",
            [
                ("CORE", "Canonical .agents/ Hub", "Commands, Skills, Hooks, Config Templates", "focal"),
                ("RUNTIME", "IDE & Tooling Adapters", "Antigravity, Claude, Cursor, Windsurf, Codex, Copilot", "external"),
                ("GOVERN", "Specs, ADRs & Task-Tracker", "docs/features/, docs/agents/, Task-Tracking.xlsx", "default"),
                ("VERIFY", "Quality, Security & Dashboard", "check_docs.py, ai_security_check.py, :4200/:4300/:4400", "store"),
            ],
        ),
        "3d-testing-pyramid.svg": _build_layered_diagram(
            "testing-pyramid",
            "Red-Green-Refactor Testing & Eval Stack",
            "Fast unit tests at the base up to ADLC trajectory and red-team evals",
            [
                ("E2E / EVAL", "E2E & ADLC Agent Evals", "Playwright, Golden, Trajectory & Red-Team Evals", "focal"),
                ("CONTRACT", "Integration & API Contracts", "REST/GraphQL schema, RLS & auth boundary tests", "default"),
                ("UNIT", "Deterministic Unit & Lint", "Red-Green-Refactor AC-* -> TEST-* suite", "store"),
            ],
        ),
        "3d-security-defense.svg": _build_layered_diagram(
            "security-defense",
            "Defense-in-Depth Security Architecture",
            "Pre-tool guardrails, OWASP LLM/Agentic checks, and secret scanning",
            [
                ("PERIMETER", "Pre-Tool & Input Guardrails", "pre_tool_guard.py, prompt injection & path checks", "focal"),
                ("APP / AUTH", "AuthN, RBAC & RLS", "Session guards, least-privilege policies & validation", "default"),
                ("SAST / SEC", "Static Audit & Secret Scan", "ai_security_check.py, gitleaks, dependency audit", "store"),
            ],
            zone_label="DEFENSE-IN-DEPTH BOUNDARY",
            arrow_labels=["SANITIZED", "AUTHORIZED"],
            legend_items=[
                ("focal", "Perimeter Guardrail"),
                ("default", "App & Auth Layer"),
                ("store", "Static Audit / Scan"),
            ],
        ),
        "3d-database-persistence.svg": _build_layered_diagram(
            "database-persistence",
            "Database & Persistence Architecture",
            "Local SQLite development mode and production PostgreSQL with RLS",
            [
                ("CONTRACT", "Domain Entities & Migrations", "docs/database.md, versioned schema migrations", "default"),
                ("ENGINE", "Transactional Repository Layer", "SQLite (:4000/:4100/:4002) & PostgreSQL Pool", "focal"),
                ("POLICY", "Row-Level Security & Audit", "Tenant isolation, backups & query-plan checks", "store"),
            ],
        ),
        "3d-api-gateway.svg": _build_pipeline_diagram(
            "api-gateway",
            "API Gateway & Request Lifecycle",
            "Edge validation, auth guard, rate limiting, and service dispatch",
            [
                ("CLIENT", "Web / Mobile Client", "HTTPS JSON / SSE stream", "external"),
                ("GUARD", "Auth & Rate Limit", "Bearer / Session + RBAC", "focal"),
                ("ROUTER", "API Route Handler", "Schema validation & DTO", "default"),
                ("DATA", "Persistence & Logs", "DB transaction + logs/", "store"),
            ],
            "REQUEST & RESPONSE BOUNDARY",
        ),
        "3d-token-optimization.svg": _build_pipeline_diagram(
            "token-optimization",
            "Dual-Budget JIT Model & Effort Routing",
            "Low-effort lean models for intake/checks; high-effort models for architecture & security",
            [
                ("INTAKE", "Job & Complexity Triage", "route_model.py · scope check", "default"),
                ("LEAN", "Routine & Lookup Tier", "low effort · fast/flash", "store"),
                ("MEDIUM", "Feature & UI Build", "medium effort · balanced", "default"),
                ("DEEP", "Plan, TDD & Security", "high effort · pro/thinking", "focal"),
            ],
            "MODEL & EFFORT ROUTING",
        ),
        "3d-cross-ide-portability.svg": _build_hub_diagram(
            "cross-ide-portability",
            "Cross-IDE Portability Engine",
            "Single .agents/ canonical source synced at runtime to selected IDEs",
            ("CANONICAL", ".agents/ Source of Truth", "Commands, Skills, Hooks & Configs"),
            [
                ("NATIVE", "Antigravity", ".agents/workflows/ & GEMINI.md", "default"),
                ("RUNTIME", "Claude Code", ".claude/ & CLAUDE.md", "external"),
                ("RUNTIME", "Cursor & Windsurf", ".cursor/ & .windsurf/", "external"),
                ("RUNTIME", "Codex & Copilot", ".codex/ & .github/prompts/", "external"),
            ],
        ),
        "3d-agentic-ecosystem.svg": _build_hub_diagram(
            "agentic-ecosystem",
            "14-Team Agentic Ecosystem Topology",
            "Orchestrator + Team 14 Guider coordinating Groups 1-4",
            ("ORCHESTRATOR", "/team-ecosystem-ca-agent", "Main Agent + Team 14 Guider"),
            [
                ("GROUP 1", "Strategy & PM", "Team 1 Kanban · Team 2 Arch", "default"),
                ("GROUP 2", "Design & Build", "Team 3 UI/UX · Team 4 Dev/AI", "default"),
                ("GROUP 3", "Verify & Ops", "Teams 5-8 QA · Teams 9-10 Ops", "default"),
                ("GROUP 4", "Docs & Growth", "Teams 11-13 Docs/BI/Growth", "default"),
            ],
        ),
        "workflow-executive-overview.svg": _build_pipeline_diagram(
            "workflow-executive-overview",
            "Executive Workflow Overview",
            "End-to-end progression from Idea & Research through Staged Build and Release",
            [
                ("STEP 1", "Research & Plan", "/plan-ca-agent", "default"),
                ("STEP 2", "System Design", "/system-design · G2", "focal"),
                ("STEP 3", "Frontend Demo", "/frontend-design :3k", "default"),
                ("STEP 4", "Backend & TDD", "/backend-design + TDD", "default"),
                ("STEP 5", "Audit & Release", "/security + /verify", "store"),
            ],
            "EXECUTIVE DELIVERY FLOW",
        ),
        "workflow-prompt-pipeline.svg": _build_pipeline_diagram(
            "workflow-prompt-pipeline",
            "JIT Prompt & Verification Pipeline",
            "Intent extraction, grill-me clarification, spec lock, and verified execution",
            [
                ("INTENT", "Scope & Domain Intake", "prune_domain + grill-me", "default"),
                ("PROMPT", "JIT Prompt Builder", "Scope-matched prompts", "focal"),
                ("LOCK", "Spec & Gate Check", "PROTOTYPE -> APPROVED", "default"),
                ("VERIFY", "Evidence Gate", "Tests, logs & checks", "store"),
            ],
            "PROMPT-TO-EXECUTION LOOP",
        ),
        "workflow-traceability-contract.svg": _build_pipeline_diagram(
            "workflow-traceability-contract",
            "Spec-to-Code Traceability Contract",
            "Every requirement maps to an Acceptance Criterion, Test ID, and Commit",
            [
                ("SPEC", "Feature / Agent Spec", "docs/features/ & agents/", "default"),
                ("CRITERIA", "Acceptance Criteria", "AC-001 .. AC-NNN", "focal"),
                ("TESTS", "Automated Tests", "TEST-001 (Red -> Green)", "default"),
                ("AUDIT", "Commit & Release Gate", "gitlogs & release-check", "store"),
            ],
            "TRACEABILITY CHAIN",
        ),
        "workflow-staged-web-dev.svg": _build_pipeline_diagram(
            "workflow-staged-web-dev",
            "Staged Web App Development",
            "Frontend-First UI verification before backend persistence, auth, and production",
            [
                ("STAGE A", "Frontend Sensory Demo", "UI & seed data (:3000)", "focal"),
                ("STAGE B", "Backend & Persistence", "APIs, DB & migrations", "default"),
                ("STAGE C", "Auth & Security", "AuthN, RBAC, RLS & CSRF", "default"),
                ("STAGE D", "Testing & Production", "E2E, CI/CD & monitoring", "store"),
            ],
            "PROGRESSIVE WEB APP STAGES",
        ),
        "workflow-5step-cyclic-loop.svg": _build_pipeline_diagram(
            "workflow-5step-cyclic-loop",
            "5-Step Cyclic Engineering Loop",
            "Read, analyze, check guidelines, update docs, and implement one spec at a time",
            [
                ("STEP 1", "Read Prompt", "Scope & constraints", "default"),
                ("STEP 2", "Analyze & Plan", "Impact, deps & risk", "default"),
                ("STEP 3", "Check Docs & Rules", "docs/ & playbooks/", "focal"),
                ("STEP 4", "Update Guidelines", "Living docs first", "default"),
                ("STEP 5", "Build One Spec", "Spec-by-spec build", "store"),
            ],
            "NON-SPECULATIVE CYCLIC LOOP",
        ),
        "flow-mission-control-dashboard.svg": _build_pipeline_diagram(
            "flow-mission-control-dashboard",
            "Mission Control Dashboard Flow",
            "Workspace scanner -> SQLite/API -> Live Kanban, 5-Gate Pipeline & Telemetry",
            [
                ("SCAN", "Workspace Scanner", "Specs, Commands, Git", "default"),
                ("API", "Fastify + SQLite", ":4000 / :4100 / :4002", "focal"),
                ("UI", "React Mission Control", "Kanban & 5-Gate Flow", "default"),
                ("SYNC", "One-Way Agent Bridge", "Read-only telemetry", "store"),
            ],
            "IN-IDE DASHBOARD ARCHITECTURE",
        ),
        "flow-cicd-devops.svg": _build_pipeline_diagram(
            "flow-cicd-devops",
            "CI/CD & Verification Gate Flow",
            "Parity, docs, manifest, security, evals, and build/test checks",
            [
                ("PARITY", "Framework Parity & Docs", "parity + check_docs.py", "default"),
                ("SECURITY", "SAST & Secret Scan", "ai_security + gitleaks", "focal"),
                ("TESTS", "Unit, Eval & Build", "run-tests + evals", "default"),
                ("DEPLOY", "Release Gate", "release-check + smoke", "store"),
            ],
            "AUTOMATED CI/CD PIPELINE",
        ),
        "flow-feature-lifecycle.svg": _build_pipeline_diagram(
            "flow-feature-lifecycle",
            "Feature Spec Lifecycle",
            "PROTOTYPE -> DRAFT -> IN REVIEW -> APPROVED -> IMPLEMENTED",
            [
                ("PROTOTYPE", "Stage A UI Prototype", "Visual demo & seed state", "default"),
                ("DRAFT", "Draft Specification", "AC-* & system design", "default"),
                ("REVIEW", "Manual Gate Review", "Task-Tracker sign-off", "focal"),
                ("APPROVED", "Locked Spec & TDD", "Red-Green-Refactor", "store"),
            ],
            "SPECIFICATION STATE MACHINE",
        ),
    }

    written: list[Path] = []
    for filename, svg_content in specs.items():
        ET.fromstring(svg_content)
        fw_path = FW_DIAGRAMS / filename
        fw_path.write_text(svg_content, encoding="utf-8", newline="\n")
        shutil.copy2(fw_path, REPO_DIAGRAMS / filename)
        written.append(fw_path)

    filenames = list(specs.keys())
    write_gallery(FW_DIAGRAMS, filenames, specs)
    write_gallery(REPO_DIAGRAMS, filenames, specs)

    print(f"Generated and XML-validated {len(written)} diagram-design 2D SVGs + gallery.html.")
    return written


def write_gallery(target_dir: Path, filenames: list[str], specs: dict[str, str] | None = None) -> None:
    cards = []
    for name in filenames:
        title = name.replace(".svg", "").replace("3d-", "").replace("-", " ").title()
        svg_inline = specs[name] if specs and name in specs else ""
        cards.append(
            f'<article class="card">'
            f'<header><h2>{escape(title)}</h2><code>{escape(name)}</code></header>'
            f'<div class="diagram-scroll">{svg_inline}</div>'
            f"</article>"
        )
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>Agentic-SDD-Vibe Diagram Gallery</title>
  <style>
    :root {{ --paper: {PAPER}; --paper-2: {PAPER_2}; --ink: {INK}; --muted: {MUTED}; --rule: {RULE_SOLID}; --accent: {ACCENT}; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; padding: 32px; background: var(--paper); color: var(--ink); font-family: {SANS_FONT}; }}
    h1 {{ font-family: {SERIF_FONT}; font-size: 30px; font-weight: 400; margin: 0 0 6px; }}
    .sub {{ color: var(--muted); font-family: {MONO_FONT}; font-size: 12px; margin-bottom: 24px; }}
    .grid {{ display: grid; grid-template-columns: 1fr; gap: 24px; max-width: 1080px; margin: 0 auto; }}
    .card {{ background: #ffffff; border: 1px solid var(--rule); border-radius: 6px; padding: 16px; }}
    .card header {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 12px; gap: 12px; flex-wrap: wrap; }}
    .card h2 {{ font-size: 15px; font-weight: 600; margin: 0; }}
    .card code {{ font-family: {MONO_FONT}; font-size: 11px; color: var(--accent); }}
    .diagram-scroll {{ overflow-x: auto; }}
    .diagram-scroll svg {{ min-width: 920px; display: block; }}
  </style>
</head>
<body>
  <main class="grid">
    <section>
      <h1>Agentic-SDD-Vibe Diagram Gallery</h1>
      <div class="sub">17 editorial 2D diagrams generated via diagram-design (no 3D slabs, no Mermaid)</div>
    </section>
    {"".join(cards)}
  </main>
</body>
</html>
"""
    (target_dir / "gallery.html").write_text(html, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    generate_all()
