#!/usr/bin/env python3
"""Generate editorial 2D SVG conversions for all Mermaid diagrams in Agentic-SDD-Vibe.

Follows the diagram-design editorial specification (docs/diagrams/style-guide.md):
- Palette: paper (#f5f5f5), paper-2 (#ececec), ink (#2d3142), muted (#4f5d75),
  soft (#5a6580), accent (#bf4520, <=2 focal nodes), link (#2e5aa8)
- Strict paint order: background -> zones -> arrows -> labels -> nodes
- Orthogonal connectors with r=8 elbows, opaque label masks, zero shadows, 4px grid
- Accessible SVG contract: role="img", aria-labelledby, <title>, <desc>
- Outputs standalone .svg files + gallery-converted.html for automated validation
"""
from __future__ import annotations

import math
import shutil
from html import escape
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
FW_ROOT = SCRIPT_DIR.parent
REPO_ROOT = FW_ROOT.parent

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


class EditorialDiagram:
    """Strict paint-order builder: background -> zones -> arrows -> labels -> nodes."""

    def __init__(self, slug: str, title: str, desc: str, width: int = 960, height: int = 440) -> None:
        self.slug = slug
        self.title = title[:60]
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

    def _style_for(self, treatment: str) -> tuple[str, str, str, str, str]:
        if treatment == "focal":
            return ACCENT_TINT, ACCENT, "1.75", ACCENT, "#ffffff"
        if treatment == "external":
            return LINK_TINT, LINK, "1.25", LINK, "#ffffff"
        if treatment == "store":
            return PAPER_2, MUTED, "1.25", MUTED, "#ffffff"
        return PAPER, INK, "1.25", INK, "#ffffff"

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
    ) -> tuple[int, int, int, int]:
        fill, stroke, sw, tag_fill, tag_text = self._style_for(treatment)
        dash = ' stroke-dasharray="4 3"' if treatment == "external" else ""
        tag_w = max(36, min(w - 24, len(tag) * 7 + 14))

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
        return (x, y, w, h)

    def table_box(
        self,
        x: int,
        y: int,
        w: int,
        tag: str,
        title: str,
        rows: list[str],
        treatment: str = "default",
    ) -> tuple[int, int, int, int]:
        h = 56 + len(rows) * 16 + 8
        h = ((h + 3) // 4) * 4
        fill, stroke, sw, tag_fill, tag_text = self._style_for(treatment)
        tag_w = max(36, min(w - 24, len(tag) * 7 + 14))
        parts = [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{PAPER}"/>',
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>',
            f'<rect x="{x + 12}" y="{y + 10}" width="{tag_w}" height="14" rx="2" fill="{tag_fill}"/>',
            f'<text x="{x + 12 + tag_w // 2}" y="{y + 20}" text-anchor="middle" fill="{tag_text}" '
            f'font-family="{MONO_FONT}" font-size="9" font-weight="700" letter-spacing="0.06em">{escape(tag.upper())}</text>',
            f'<text x="{x + 12}" y="{y + 42}" fill="{INK}" font-family="{SANS_FONT}" '
            f'font-size="13" font-weight="600">{escape(title)}</text>',
            f'<line x1="{x}" y1="{y + 50}" x2="{x + w}" y2="{y + 50}" stroke="{RULE}" stroke-width="1"/>',
        ]
        ry = y + 66
        for r in rows:
            parts.append(
                f'<text x="{x + 12}" y="{ry}" fill="{MUTED}" font-family="{MONO_FONT}" font-size="10">{escape(r)}</text>'
            )
            ry += 16
        self.nodes.append("\n  ".join(parts))
        return (x, y, w, h)

    def start_dot(self, cx: int, cy: int) -> None:
        self.nodes.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')

    def end_dot(self, cx: int, cy: int) -> None:
        self.nodes.append(
            f'<circle cx="{cx}" cy="{cy}" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>\n  '
            f'<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>'
        )

    def lifeline(self, cx: int, y_top: int, y_bot: int, tag: str, title: str, treatment: str = "default") -> int:
        w = max(136, len(title) * 8 + 28)
        w = ((w + 3) // 4) * 4
        x = cx - w // 2
        self.arrows.append(
            f'<line x1="{cx}" y1="{y_top + 52}" x2="{cx}" y2="{y_bot}" stroke="{RULE_SOLID}" stroke-width="1.25" stroke-dasharray="4 4"/>'
        )
        self.node(x, y_top, w, 52, tag, title, "", treatment)
        return cx

    def seq_msg(self, x1: int, x2: int, y: int, label: str, dashed: bool = False, role: str = "muted") -> None:
        color = ACCENT if role == "accent" else (LINK if role == "link" else MUTED)
        marker = f"url(#arrow-{role})" if role in ("accent", "link") else "url(#arrow)"
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.arrows.append(
            f'<path d="M {x1} {y} L {x2} {y}" fill="none" stroke="{color}" stroke-width="1.5"{dash} marker-end="{marker}"/>'
        )
        if label:
            lx = (x1 + x2) // 2
            ly = y - 10
            lbl = label.upper()[:18]
            mw = max(36, min(160, len(lbl) * 6 + 12))
            self.labels.append(
                f'<rect x="{lx - mw // 2}" y="{ly - 6}" width="{mw}" height="12" rx="2" fill="{PAPER}"/>\n  '
                f'<text x="{lx}" y="{ly + 3}" text-anchor="middle" fill="{color}" '
                f'font-family="{MONO_FONT}" font-size="9" font-weight="600" letter-spacing="0.04em">{escape(lbl)}</text>'
            )

    def seq_self(self, x: int, y: int, label: str, role: str = "muted") -> None:
        color = ACCENT if role == "accent" else (LINK if role == "link" else MUTED)
        marker = f"url(#arrow-{role})" if role in ("accent", "link") else "url(#arrow)"
        d = _rounded_ortho_path([(x, y), (x + 36, y), (x + 36, y + 24), (x, y + 24)], r=6)
        self.arrows.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5" marker-end="{marker}"/>')
        if label:
            lx = x + 44
            ly = y + 12
            lbl = label.upper()[:16]
            mw = max(36, min(140, len(lbl) * 6 + 12))
            self.labels.append(
                f'<rect x="{lx}" y="{ly - 6}" width="{mw}" height="12" rx="2" fill="{PAPER}"/>\n  '
                f'<text x="{lx + 4}" y="{ly + 3}" text-anchor="start" fill="{color}" '
                f'font-family="{MONO_FONT}" font-size="9" font-weight="600">{escape(lbl)}</text>'
            )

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
                ly = (y1 + y2) // 2 - 14
            else:
                lx, ly = label_pos
            lbl = label.upper()[:14]
            mw = max(28, min(140, len(lbl) * 6 + 10))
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
            f'  <title id="{t_id}">{escape(self.title)}</title>',
            f'  <desc id="{d_id}">{escape(self.desc)}</desc>',
            "  <defs>",
            f'    <pattern id="dot-grid-{self.slug}" width="16" height="16" patternUnits="userSpaceOnUse">',
            f'      <circle cx="1" cy="1" r="0.8" fill="{RULE_SOLID}" fill-opacity="0.5"/>',
            "    </pattern>",
            f'    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
            f'      <path d="M 1 1 L 9 5 L 1 9 z" fill="{MUTED}"/>',
            "    </marker>",
            f'    <marker id="arrow-accent" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
            f'      <path d="M 1 1 L 9 5 L 1 9 z" fill="{ACCENT}"/>',
            "    </marker>",
            f'    <marker id="arrow-link" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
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


def _h_chain(
    d: EditorialDiagram,
    specs: list[tuple[str, str, str, str]],
    edge_labels: list[str],
    x0: int = 32,
    y0: int = 120,
    w: int = 168,
    h: int = 72,
    gap: int = 44,
) -> None:
    """Lay out a clean horizontal chain of nodes with orthogonal arrows."""
    for i, (tag, title, sub, tr) in enumerate(specs):
        nx = x0 + i * (w + gap)
        d.node(nx, y0, w, h, tag, title, sub, tr)
        if i > 0:
            px_end = x0 + (i - 1) * (w + gap) + w
            lbl = edge_labels[i - 1] if i - 1 < len(edge_labels) else ""
            role = "accent" if tr == "focal" else "muted"
            d.arrow([(px_end, y0 + h // 2), (nx, y0 + h // 2)], lbl, role=role, label_pos=((px_end + nx) // 2, y0 + h // 2 - 14))


def _v_chain(
    d: EditorialDiagram,
    specs: list[tuple[str, str, str, str]],
    edge_labels: list[str],
    x0: int = 240,
    y0: int = 92,
    w: int = 480,
    h: int = 68,
    gap: int = 28,
) -> None:
    """Lay out a clean vertical chain of nodes with orthogonal arrows."""
    cx = x0 + w // 2
    for i, (tag, title, sub, tr) in enumerate(specs):
        ny = y0 + i * (h + gap)
        d.node(x0, ny, w, h, tag, title, sub, tr)
        if i > 0:
            py_end = y0 + (i - 1) * (h + gap) + h
            lbl = edge_labels[i - 1] if i - 1 < len(edge_labels) else ""
            role = "accent" if tr == "focal" else "muted"
            d.arrow([(cx, py_end), (cx, ny)], lbl, role=role, label_pos=(cx + 72, (py_end + ny) // 2))


# ---------------------------------------------------------------------------
# 1. Command Lifecycle & Execution (ADLC / SDLC)
# ---------------------------------------------------------------------------
def build_cmd_lifecycle(slug: str, include_team: bool) -> EditorialDiagram:
    h = 540 if include_team else 520
    d = EditorialDiagram(slug, "Slash Command Lifecycle State Machine", "Plan -> Spec Check -> Task -> Execution -> Quality -> Release Gate", 1080, h)
    d.zone(32, 84, 1016, 108, "PHASE 1: PLANNING & SPEC LOCK")
    d.start_dot(56, 144)
    d.node(84, 112, 224, 68, "PLAN", "/plan-ca-agent", "Read-Only R&D", "default")
    d.node(388, 112, 240, 68, "SPEC", "/spec-check-ca-agent", "AC Traceability", "focal")
    d.node(708, 112, 240, 68, "TASK", "/task-ca-agent", "Harness Init", "default")
    d.arrow([(63, 144), (84, 144)])
    d.arrow([(308, 144), (388, 144)], "AC LOCK", label_pos=(348, 130))
    d.arrow([(628, 144), (708, 144)], "INIT", label_pos=(668, 130))

    d.zone(32, 208, 1016, 112, "PHASE 2: EXECUTION (RED -> GREEN -> RUNTIME)")
    d.node(56, 236, 208, 68, "RED", "/testing-ca-agent", "Confirm Fail", "default")
    d.node(304, 236, 208, 68, "GREEN", "/tdd-ca-agent", "Satisfy Tests", "focal")
    d.node(552, 236, 208, 68, "BUILD", "/implement-ca-agent", "Bounded Code", "default")
    d.node(800, 236, 208, 68, "RUN", "/run-ca-agent", "Runtime Check", "external")
    d.arrow([(828, 180), (828, 196), (160, 196), (160, 236)], "EXEC", label_pos=(490, 196))
    d.arrow([(264, 272), (304, 272)])
    d.arrow([(512, 272), (552, 272)])
    d.arrow([(760, 272), (800, 272)])

    d.zone(32, 336, 1016, 112, "PHASE 3: QUALITY & RELEASE GATE")
    d.node(56, 364, 208, 68, "REVIEW", "/review-ca-agent", "Clean Diff", "default")
    d.node(300, 364, 208, 68, "VERIFY", "/verify-ca-agent", "AC Scorecard", "default")
    d.node(544, 364, 208, 68, "SAST", "/security-audit-ca-agent", "Security Scan", "default")
    d.node(788, 364, 204, 68, "RELEASE", "/release-check-ca-agent", "Production Ship", "external")
    d.end_dot(1024, 398)
    d.arrow([(904, 304), (904, 324), (160, 324), (160, 364)], "VERIFY", label_pos=(530, 324))
    d.arrow([(264, 398), (300, 398)])
    d.arrow([(508, 398), (544, 398)])
    d.arrow([(752, 398), (788, 398)])
    d.arrow([(992, 398), (1015, 398)])

    tools = ["team-ecosystem", "errorlogs", "gitlogs", "handoff", "change-request"] if include_team else ["errorlogs", "gitlogs", "handoff", "change-request"]
    d.zone(32, 464, 1016, 48, "SUPPORT TOOLS: " + "  |  ".join(f"/{t}-ca-agent" for t in tools))
    d.legend([("default", "Phase Step"), ("focal", "Primary Gate"), ("external", "Runtime / Release")])
    return d


def build_cmd_execution_pipeline() -> EditorialDiagram:
    d = EditorialDiagram("cmd-execution-pipeline", "Command Execution & Governance Pipeline", "Developer invocation through contract validation, gate, and audit trail", 1220, 300)
    _h_chain(
        d,
        [
            ("INPUT", "Developer Prompt", "/<name>-ca-agent", "default"),
            ("CHECK", "Contract Validator", "YAML Frontmatter", "default"),
            ("GATE", "Human Lead Gate", "Authorizes Exec", "focal"),
            ("EXEC", "Agent Execution", "Tool Calls", "default"),
            ("STORE", "Audit Trail", "logs/*.log", "store"),
            ("OUT", "Return Evidence", "Chat & UI Report", "external"),
        ],
        ["PARSE", "GATE", "APPROVE", "PIPE", "RETURN"],
        x0=24, y0=108, w=152, h=72, gap=52,
    )
    d.legend([("default", "Step"), ("focal", "Human Gate"), ("store", "Logs"), ("external", "Report")])
    return d


# ---------------------------------------------------------------------------
# 2. .agents/ Portability & Discovery
# ---------------------------------------------------------------------------
def build_agents_portability(slug: str, cmds: str, skills: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, ".agents Canonical Asset Store & IDE Portability", "Cross-IDE walk-up directory discovery from .agents/ single source of truth", 960, 440)
    d.zone(32, 84, 360, 300, ".AGENTS/ CANONICAL STORE")
    d.node(52, 116, 320, 56, "CMDS", "commands/ Catalog", cmds, "focal")
    d.node(52, 184, 320, 56, "SKILLS", "skills/ Playbooks", skills, "default")
    d.node(52, 252, 320, 56, "HOOKS", "hooks/ & hooks.json", "Session / Tool Hooks", "default")
    d.node(52, 320, 320, 56, "TMPL", "templates/ Contracts", "Task & Completion", "store")

    d.zone(548, 84, 380, 300, "SUPPORTED AI HOST IDES")
    d.node(568, 116, 340, 56, "IDE", "Claude Code", "Anthropic CLI", "external")
    d.node(568, 184, 340, 56, "IDE", "Cursor / Windsurf", "VS Code Forks", "external")
    d.node(568, 252, 340, 56, "IDE", "Antigravity", "Native Engine", "focal")
    d.node(568, 320, 340, 56, "IDE", "OpenCode / Extensions", "VS Code / AI Tools", "external")

    d.arrow([(392, 236), (548, 236)], "WALK-UP", role="accent", label_pos=(470, 222))
    d.legend([("focal", "Canonical / Native"), ("default", "Assets"), ("store", "Contracts"), ("external", "Host IDEs")])
    return d


def build_agents_discovery(slug: str, count_sub: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, "Zero-Touch Walk-Up IDE Discovery", "Workspace root discovery of commands, skills, and hooks into chat palette", 960, 360)
    d.node(32, 148, 196, 72, "STORE", "Workspace Root", ".agents/ Store", "store")
    d.node(320, 84, 240, 60, "PARSE", "Parse Commands", "commands/*.md", "default")
    d.node(320, 156, 240, 60, "LOAD", "Load Skills", "skills/*/SKILL.md", "default")
    d.node(320, 228, 240, 60, "BIND", "Bind Lifecycle Hooks", "hooks.json -> py", "default")
    d.node(668, 148, 260, 72, "UI", "IDE Chat Palette", count_sub, "focal")

    d.arrow([(228, 168), (260, 168), (260, 114), (320, 114)], "SCAN", label_pos=(260, 98))
    d.arrow([(228, 184), (320, 184)])
    d.arrow([(228, 200), (288, 200), (288, 258), (320, 258)])
    d.arrow([(560, 114), (620, 114), (620, 168), (668, 168)])
    d.arrow([(560, 184), (668, 184)], "REGISTER", role="accent", label_pos=(614, 168))
    d.arrow([(560, 258), (596, 258), (596, 200), (668, 200)])
    d.legend([("store", "Root"), ("default", "Discovery"), ("focal", "Chat Autocomplete")])
    return d


# ---------------------------------------------------------------------------
# 3. ADRs, Design, Domains, Error Tracker
# ---------------------------------------------------------------------------
def build_adr_lifecycle() -> EditorialDiagram:
    d = EditorialDiagram("adr-lifecycle", "Architecture Decision Record (ADR) Lifecycle", "State transitions from Proposed through Accepted, Superseded, Deprecated, or Rejected", 960, 360)
    d.start_dot(44, 168)
    d.node(76, 132, 184, 72, "STATE", "Proposed", "Draft from Template", "default")
    d.node(344, 92, 212, 72, "STATE", "Accepted", "Human Sign-Off", "focal")
    d.node(344, 208, 212, 72, "STATE", "Rejected", "Alternative Selected", "store")
    d.node(656, 92, 224, 72, "STATE", "Superseded", "Replaced by Newer ADR", "external")
    d.node(656, 208, 224, 72, "STATE", "Deprecated", "Retired Architecture", "store")
    d.end_dot(920, 128)
    d.end_dot(920, 244)

    d.arrow([(51, 168), (76, 168)])
    d.arrow([(260, 152), (300, 152), (300, 128), (344, 128)], "SIGN-OFF", role="accent", label_pos=(300, 112))
    d.arrow([(260, 184), (300, 184), (300, 244), (344, 244)], "REJECT", label_pos=(300, 260))
    d.arrow([(556, 128), (656, 128)], "REPLACE", label_pos=(606, 114))
    d.arrow([(556, 148), (604, 148), (604, 244), (656, 244)], "RETIRE", label_pos=(604, 260))
    d.arrow([(880, 128), (911, 128)])
    d.arrow([(880, 244), (911, 244)])
    d.legend([("default", "Draft"), ("focal", "Accepted"), ("external", "Superseded"), ("store", "Closed")])
    return d


def build_design_breakpoints() -> EditorialDiagram:
    d = EditorialDiagram("design-responsive-breakpoints", "Responsive Layout Breakpoint Scale", "Fluid expansion from mobile 1-column stack to ultra-wide auto-grid", 1040, 280)
    _h_chain(
        d,
        [
            ("XS", "Mobile (< 640px)", "1-Col Stack, 12px", "default"),
            ("MD", "Tablet (640-1024)", "2-Col Bento, 16px", "default"),
            ("LG", "Desktop (1024-1440)", "3-4 Cols, 20px", "focal"),
            ("XL", "Ultra-Wide (>1440)", "Fluid Grid, 24px", "external"),
        ],
        ["EXPAND", "EXPAND", "EXPAND"],
        x0=28, y0=108, w=196, h=72, gap=60,
    )
    d.legend([("default", "Viewport"), ("focal", "Primary Target"), ("external", "Wide Fluid")])
    return d


def build_domains_hierarchy() -> EditorialDiagram:
    d = EditorialDiagram("domains-extension-hierarchy", "Domain Rule Extension Hierarchy", "Core baseline rules extended by industry domains to govern production code", 960, 392)
    d.node(32, 168, 212, 76, "CORE", "Core Baseline", "rules.md + constitution", "store")
    d.node(364, 84, 232, 56, "WEB", "Web & Frontend", "SSR, A11y (web.md)", "default")
    d.node(364, 152, 232, 56, "FIN", "FinTech / Regulated", "PCI-DSS (fintech.md)", "default")
    d.node(364, 220, 232, 56, "MED", "HealthTech / HIPAA", "Privacy (health.md)", "default")
    d.node(364, 288, 232, 56, "AIML", "AI & Machine Learning", "Drift (aiml.md)", "external")
    d.node(716, 168, 212, 76, "CODE", "Production Code", "Verified Modules", "focal")

    src_ys = [184, 198, 212, 226]
    dst_ys = [112, 180, 248, 316]
    in_xs = [268, 286, 304, 322]
    out_xs = [620, 638, 656, 674]
    for i in range(4):
        d.arrow([(244, src_ys[i]), (in_xs[i], src_ys[i]), (in_xs[i], dst_ys[i]), (364, dst_ys[i])], "EXTEND" if i == 0 else "", label_pos=(268, 96))
        d.arrow([(596, dst_ys[i]), (out_xs[i], dst_ys[i]), (out_xs[i], src_ys[i]), (716, src_ys[i])], "GOVERN" if i == 0 else "", role="accent" if i == 3 else "muted", label_pos=(620, 96))
    d.legend([("store", "Baseline"), ("default", "Domain Packs"), ("external", "AI/ML"), ("focal", "Governed Code")])
    return d


def build_error_tracker() -> EditorialDiagram:
    d = EditorialDiagram("error-tracker-lifecycle", "Defect Triage & Red-Green Verification", "Five-stage defect resolution from ERR-### intake to verified closure", 1120, 280)
    _h_chain(
        d,
        [
            ("LOG", "1. Defect Logged", "Assign ERR-###", "default"),
            ("RCA", "2. Root Cause", "Reproduce State", "default"),
            ("RED", "3. Failing Test", "Scaffold Contract", "focal"),
            ("FIX", "4. Minimal Fix", "Pass & Refactor", "default"),
            ("DONE", "5. Verify & Close", "Status RESOLVED", "external"),
        ],
        ["REPRO", "TEST", "PATCH", "CLOSE"],
        x0=24, y0=108, w=164, h=72, gap=56,
    )
    d.legend([("default", "Step"), ("focal", "Red Regression"), ("external", "Resolved")])
    return d


# ---------------------------------------------------------------------------
# 4. Granular Feature Workflow (ADLC / SDLC / Vibe)
# ---------------------------------------------------------------------------
def build_granular_workflow(slug: str, cmd_count: str, port: str, step5: str, step6: str, step8: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, "Granular Feature-by-Feature Workflow", "Spec-by-spec pacing from Step 0 command check through Stage A/B/C and release", 960, 560)
    # 3x3 clean orthogonal grid
    d.node(32, 88, 268, 68, "STEP 0", f"Verify {cmd_count} Commands", "*-ca-agent Ready", "default")
    d.node(344, 88, 268, 68, "STEP 1", "Domain & System Design", "Dev + /plan-ca-agent", "default")
    d.node(656, 88, 268, 68, "STEP 2", "Format & Tiering", "Flat vs Modular", "default")

    d.node(656, 204, 268, 68, "STEP 3", "Author Living Spec", "PROTOTYPE -> DRAFT", "default")
    d.node(344, 204, 268, 68, "STEP 4", "Stage A: UI Demo", "/run-ca-agent (:3000)", "focal")
    d.node(32, 204, 268, 68, "STEP 5", "Spec Lock & Gate", step5, "focal")

    d.node(32, 320, 268, 68, "STEP 6", "Stage B/C: TDD Cycle", step6, "default")
    d.node(344, 320, 268, 68, "STEP 7", "Audit, Logs & Sync", f"logs/*.log + :{port}", "default")
    d.node(656, 320, 268, 68, "GATE", "Next FEAT-###?", "1 Spec at a Time", "external")

    d.node(656, 432, 268, 68, "STEP 8", "Security & Release", step8, "external")

    d.arrow([(300, 122), (344, 122)])
    d.arrow([(612, 122), (656, 122)])
    d.arrow([(790, 156), (790, 204)])
    d.arrow([(656, 238), (612, 238)])
    d.arrow([(344, 238), (300, 238)])
    d.arrow([(166, 272), (166, 320)])
    d.arrow([(300, 354), (344, 354)])
    d.arrow([(612, 354), (656, 354)])
    d.arrow([(790, 388), (790, 432)], "ALL DONE", label_pos=(848, 410))
    d.arrow([(924, 354), (944, 354), (944, 72), (478, 72), (478, 88)], "YES: NEXT", role="accent", label_pos=(740, 72))
    d.legend([("default", "Workflow Step"), ("focal", "UI & Spec Gate"), ("external", "Loop / Release")])
    return d


# ---------------------------------------------------------------------------
# 5. System Architecture (HLD Topology, Sequence, Circuit Breaker)
# ---------------------------------------------------------------------------
def build_sysarch_hld() -> EditorialDiagram:
    d = EditorialDiagram("sysarch-hld-topology", "High-Level System Architecture Topology", "Ingress edge security, routing gateway, application core, and persistence tiers", 1040, 560)
    d.zone(32, 84, 976, 124, "INGRESS & EDGE SECURITY BOUNDARY")
    d.node(52, 116, 240, 72, "CLIENT", "Client Viewports", "Web / Mobile / B2B", "external")
    d.node(392, 116, 256, 72, "EDGE", "Anycast DNS + WAF + CDN", "TLS Term & Edge Cache", "default")
    d.node(748, 116, 240, 72, "GW", "API Gateway & Auth", "JWT & Session Guard", "focal")

    d.zone(32, 228, 976, 120, "APPLICATION CORE TIER")
    d.node(52, 260, 280, 72, "CORE", "Core Server", "Modular Monolith", "focal")
    d.node(380, 260, 280, 72, "ASYNC", "Worker Pool", "Background Jobs", "default")
    d.node(708, 260, 280, 72, "OBS", "Observability", "OTel & Winston Logs", "store")

    d.zone(32, 368, 976, 124, "PERSISTENCE, CACHE & STREAMING TIER")
    d.node(52, 400, 212, 72, "DB", "PostgreSQL ACID", "Primary + Replicas", "store")
    d.node(292, 400, 212, 72, "CACHE", "Redis Store", "Session & Rate Limits", "store")
    d.node(532, 400, 212, 72, "QUEUE", "Message Broker", "Kafka / Streams", "store")
    d.node(772, 400, 216, 72, "BLOB", "Object Store", "S3 / GCS Buckets", "store")

    d.arrow([(292, 152), (392, 152)], "HTTPS", role="link", label_pos=(342, 138))
    d.arrow([(648, 152), (748, 152)], "PROXY", label_pos=(698, 138))
    d.arrow([(868, 188), (868, 216), (192, 216), (192, 260)], "SESSION", role="accent", label_pos=(530, 216))
    d.arrow([(332, 296), (380, 296)], "JOBS")
    d.arrow([(660, 296), (708, 296)], "LOGS", dashed=True)
    d.arrow([(158, 332), (158, 400)], "ACID", label_pos=(126, 362))
    d.arrow([(240, 332), (240, 358), (398, 358), (398, 400)], "CACHE", label_pos=(330, 358))
    d.arrow([(460, 332), (460, 358), (638, 358), (638, 400)], "EVENTS", label_pos=(560, 358))
    d.arrow([(580, 332), (580, 352), (880, 352), (880, 400)], "ASSETS", dashed=True, label_pos=(760, 352))
    d.legend([("external", "Clients"), ("default", "Edge / Workers"), ("focal", "Gateway & Core"), ("store", "Data & Logs")])
    return d


def build_sysarch_sequence() -> EditorialDiagram:
    d = EditorialDiagram("sysarch-idempotency-sequence", "Idempotent Order Mutation Sequence", "Distributed lock, ACID outbox transaction, and cached idempotency replay", 1040, 500)
    xs = [96, 264, 432, 600, 768, 936]
    d.lifeline(xs[0], 84, 444, "ACTOR", "Client", "external")
    d.lifeline(xs[1], 84, 444, "GW", "API Gateway", "default")
    d.lifeline(xs[2], 84, 444, "SVC", "Core Service", "focal")
    d.lifeline(xs[3], 84, 444, "CACHE", "Redis Idemp", "store")
    d.lifeline(xs[4], 84, 444, "DB", "Primary DB", "store")
    d.lifeline(xs[5], 84, 444, "MQ", "Message Broker", "default")

    d.seq_msg(xs[0], xs[1], 160, "POST /orders", role="link")
    d.seq_msg(xs[1], xs[2], 188, "FORWARD")
    d.seq_msg(xs[2], xs[3], 216, "GET idemp:X")

    d.zone(72, 232, 556, 68, "ALT: KEY ALREADY EXISTS")
    d.seq_msg(xs[3], xs[2], 260, "CACHED PAYLOAD", dashed=True)
    d.seq_msg(xs[2], xs[0], 284, "200 OK REPLAY", dashed=True)

    d.zone(72, 308, 892, 132, "ELSE: KEY IS NEW (LOCK + ACID OUTBOX)")
    d.seq_msg(xs[2], xs[3], 336, "LOCK lock:X 10s", role="accent")
    d.seq_msg(xs[2], xs[4], 360, "ACID TX + OUTBOX")
    d.seq_msg(xs[4], xs[2], 380, "COMMIT OK", dashed=True)
    d.seq_msg(xs[2], xs[5], 400, "OrderCreatedEvent")
    d.seq_msg(xs[2], xs[3], 420, "SAVE & UNLOCK")
    d.seq_msg(xs[2], xs[0], 436, "201 CREATED", dashed=True, role="accent")
    d.legend([("external", "Client"), ("focal", "Core Service"), ("store", "Redis / DB"), ("default", "GW / MQ")])
    return d


def build_sysarch_circuit_breaker() -> EditorialDiagram:
    d = EditorialDiagram("sysarch-circuit-breaker", "Circuit Breaker State Machine", "Closed, Open, and Half-Open transitions under failure thresholds and probe windows", 960, 320)
    d.start_dot(52, 152)
    d.node(88, 116, 200, 72, "STATE", "Closed", "Normal Traffic", "default")
    d.node(380, 116, 200, 72, "STATE", "Open", "Fail-Fast Mode", "focal")
    d.node(672, 116, 220, 72, "STATE", "HalfOpen", "Probe Window", "external")

    d.arrow([(59, 152), (88, 152)])
    d.arrow([(288, 152), (380, 152)], "FAIL > 50%", role="accent", label_pos=(334, 136))
    d.arrow([(580, 152), (672, 152)], "WAIT 30S", label_pos=(626, 136))
    d.arrow([(782, 116), (782, 84), (188, 84), (188, 116)], "3 PROBES OK", label_pos=(485, 84))
    d.arrow([(782, 188), (782, 224), (480, 224), (480, 188)], "PROBE FAILS", role="accent", label_pos=(632, 224))
    d.legend([("default", "Healthy"), ("focal", "Tripped"), ("external", "Probing")])
    return d


# ---------------------------------------------------------------------------
# 6. Guides (Activation, RMS, SMS, Production, Team, Token Opt)
# ---------------------------------------------------------------------------
def build_activation_guide(slug: str, ready_sub: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, "IDE Bootstrap & Activation Pipeline", "Trigger -> bootstrap validation -> cross-IDE adapter sync -> ready state", 960, 440)
    d.node(32, 172, 200, 72, "TRIGGER", "Activate Trigger", "/activate-ca-agent", "focal")
    d.node(284, 164, 224, 88, "ENGINE", "Bootstrap Engine", "init + sync + check", "default")
    d.node(580, 88, 220, 64, "IDE", "Antigravity", ".agents/workflows + skills", "external")
    d.node(580, 176, 220, 64, "IDE", "Claude Code", ".claude/commands + skills", "external")
    d.node(580, 264, 220, 64, "IDE", "Cursor / Codex / Gh", "Multi-IDE Adapters", "external")
    d.node(580, 344, 348, 56, "READY", "Workspace Ready", ready_sub, "focal")

    d.arrow([(232, 208), (284, 208)])
    for i, ty in enumerate((120, 208, 296)):
        sy = 188 + i * 20
        mx = 528 + i * 16
        rx = 828 + i * 20
        d.arrow([(508, sy), (mx, sy), (mx, ty), (580, ty)])
        d.arrow([(800, ty), (rx, ty), (rx, 344)])
    d.legend([("focal", "Trigger / Ready"), ("default", "Bootstrap"), ("external", "IDE Targets")])
    return d


def build_guide_steps_5(slug: str, title: str, desc: str, steps: list[tuple[str, str, str, str]], edge_labels: list[str]) -> EditorialDiagram:
    d = EditorialDiagram(slug, title, desc, 960, 480)
    _v_chain(d, steps, edge_labels, x0=180, y0=80, w=600, h=56, gap=22)
    d.legend([("default", "Stage"), ("focal", "UI / Spec Gate"), ("external", "Release")])
    return d


def build_production_guide(slug: str, p3_sub: str, p4_sub: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, "Universal Production Workflow (4 Phases)", "Architecture & Vibe -> Frontend Sensory Demo -> Spec Lock & TDD -> Audit & Ship", 1040, 280)
    _h_chain(
        d,
        [
            ("P1", "1. Arch & Vibe", "Domain + HLD/LLD", "default"),
            ("P2", "2. Sensory Demo", "/run-ca-agent (:3000)", "focal"),
            ("P3", "3. Spec Lock & TDD", p3_sub, "focal"),
            ("P4", "4. Audit & Ship", p4_sub, "external"),
        ],
        ["SIGN-OFF", "UI OK", "GREEN"],
        x0=28, y0=108, w=192, h=72, gap=64,
    )
    d.legend([("default", "Discovery"), ("focal", "UI & TDD Gate"), ("external", "Release")])
    return d


def build_team_orchestration() -> EditorialDiagram:
    d = EditorialDiagram("guide-team-orchestration", "14-Team Ecosystem Orchestration", "Developer sign-off via Team 14 guider across Groups 1-4", 1000, 380)
    d.node(28, 168, 184, 76, "HUMAN", "Developer", "Human Authority", "focal")
    d.node(268, 168, 224, 76, "GUIDER", "Main Agent + Team 14", "Step-by-Step Guider", "focal")
    d.node(604, 84, 364, 56, "GRP 1", "Strategy & PM (Teams 1-2)", "Step 1-2 & 4", "default")
    d.node(604, 152, 364, 56, "GRP 2", "Design & Build (Teams 3-4)", "Step 3 & 5", "default")
    d.node(604, 220, 364, 56, "GRP 3", "Verify & Ops (Teams 5-10)", "Step 6, 8 & 9", "external")
    d.node(604, 288, 364, 56, "GRP 4", "Docs, BI & Growth (11-13)", "Step 1, 7 & 9", "store")

    d.arrow([(212, 206), (268, 206)], "INVOKE", label_pos=(240, 192))
    for i, (ty, lbl) in enumerate([(112, "1-2, 4"), (180, "3, 5"), (248, "6, 8-9"), (316, "1, 7, 9")]):
        sy = 184 + i * 14
        mx = 516 + i * 18
        d.arrow([(492, sy), (mx, sy), (mx, ty), (604, ty)], lbl, label_pos=(548, ty - 14))
    d.legend([("focal", "Human & Guider"), ("default", "Build Groups"), ("external", "Verify & Ops"), ("store", "Docs & BI")])
    return d


def build_team_14_topology() -> EditorialDiagram:
    d = EditorialDiagram("guide-team-14-topology", "14-Team End-to-End Delivery Topology", "Coordinated handoffs across Strategy, Build, Verify/Ops, and Growth teams", 1040, 560)
    d.node(32, 84, 208, 64, "HUMAN", "Developer Gates", "Sign-Off Authority", "focal")
    d.node(284, 84, 232, 64, "TEAM 14", "Workflow Guider", "Steps 0-9 Orchestrator", "focal")
    d.arrow([(240, 116), (284, 116)], "GATES")

    d.zone(32, 168, 484, 116, "GROUP 1: STRATEGY & PM")
    d.node(48, 200, 212, 68, "TEAM 2", "Arch & REA", "Steps 1-2: HLD/LLD", "default")
    d.node(288, 200, 212, 68, "TEAM 1", "PM / Kanban", "Step 4: Task Sync", "default")

    d.zone(540, 168, 468, 116, "GROUP 2: DESIGN & CORE BUILD")
    d.node(556, 200, 208, 68, "TEAM 3", "UI/UX & Brand", "Step 3: :3000 Demo", "default")
    d.node(784, 200, 208, 68, "TEAM 4", "Core Dev / AI / DB", "Step 5: TDD Build", "default")

    d.zone(32, 304, 976, 108, "GROUP 3: VERIFY, SECURITY & OPS (STEPS 6, 8, 9)")
    for idx, (t, n, s) in enumerate([
        ("TEAM 5", "Testing", "Unit/Int"),
        ("TEAM 6", "Security", "SAST"),
        ("TEAM 7", "Review", "Diff Gate"),
        ("TEAM 8", "QA", "E2E"),
        ("TEAM 9", "Deploy Ops", "Step 8"),
        ("TEAM 10", "24/7 Ops", "Step 9"),
    ]):
        tx = 48 + idx * 160
        d.node(tx, 332, 144, 64, t, n, s, "external" if idx >= 4 else "default")
        if idx > 0:
            d.arrow([(tx - 16, 364), (tx, 364)])

    d.zone(32, 428, 976, 92, "GROUP 4: DOCS, BI & GROWTH")
    d.node(48, 452, 296, 56, "TEAM 12", "BI / ROI / Finance", "Step 1 & 9 Metrics", "store")
    d.node(372, 452, 296, 56, "TEAM 11", "Docs / PRD / PPT", "Step 7 Packaging", "store")
    d.node(696, 452, 296, 56, "TEAM 13", "Brand / SEO / GEO", "Steps 1, 7 & 9", "store")

    d.arrow([(400, 148), (400, 160), (154, 160), (154, 200)], "STEP 1", label_pos=(260, 160))
    d.arrow([(260, 234), (288, 234)])
    d.arrow([(500, 234), (556, 234)], "STEP 3")
    d.arrow([(764, 234), (784, 234)])
    d.arrow([(888, 268), (888, 296), (120, 296), (120, 332)], "STEP 6", label_pos=(500, 296))
    d.arrow([(600, 396), (600, 420), (520, 420), (520, 452)], "STEP 7", label_pos=(560, 420))
    d.legend([("focal", "Human & Guider"), ("default", "Build & QA"), ("external", "Deploy & Ops"), ("store", "Docs & BI")])
    return d


def build_token_opt(slug: str, port: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, "Dual-Budget Token Optimization Routing", "Complexity gate routing tasks between Full-Potential Pro and Lean-Burn Lite modes", 960, 400)
    d.node(32, 160, 184, 68, "INPUT", "Incoming Task", "Dev Step / Prompt", "default")
    d.node(260, 160, 204, 68, "GATE", "High Complexity?", "Arch / Math / Sec", "focal")
    d.node(532, 92, 240, 76, "PRO", "Full-Potential Mode", "Pro + /plan-ca-agent", "focal")
    d.node(532, 224, 240, 76, "LITE", "Lean-Burn Mode", "Fast + Targeted Reads", "external")
    d.node(816, 160, 116, 68, "STORE", "Telemetry", f"Port {port}", "store")

    d.arrow([(216, 194), (260, 194)])
    d.arrow([(464, 180), (496, 180), (496, 130), (532, 130)], "YES", role="accent", label_pos=(496, 114))
    d.arrow([(464, 208), (496, 208), (496, 262), (532, 262)], "NO", role="link", label_pos=(496, 276))
    d.arrow([(772, 130), (794, 130), (794, 180), (816, 180)])
    d.arrow([(772, 262), (794, 262), (794, 208), (816, 208)])
    d.legend([("default", "Input"), ("focal", "Gate & Pro"), ("external", "Lean-Burn"), ("store", "Telemetry")])
    return d


# ---------------------------------------------------------------------------
# 7. Project Dashboard Architecture (CONTROL_FLOW, DFD, HLD, LLD, UML, USE_CASES, WORKFLOW)
# ---------------------------------------------------------------------------
def build_dash_control_flow_api() -> EditorialDiagram:
    d = EditorialDiagram("dash-control-flow-api", "Backend API Request & Error Control Flow", "Validation, domain service/DbAdapter execution, and sanitized error logging", 960, 420)
    d.node(32, 88, 176, 64, "REQ", "HTTP Request", "Incoming API Call", "external")
    d.node(248, 88, 176, 64, "LOG", "Sanitized Log", "Request Telemetry", "store")
    d.node(464, 88, 184, 64, "GATE", "Valid Payload?", "Schema Check", "focal")
    d.node(720, 88, 208, 64, "ERR", "400 Bad Request", "Error JSON", "store")

    d.node(464, 204, 184, 64, "ROUTE", "Route Handler", "Fastify Controller", "default")
    d.node(248, 204, 184, 64, "SVC", "Domain Service", "DbAdapter Query", "default")
    d.node(32, 204, 176, 64, "GATE", "DB Succeeded?", "Query Result", "focal")

    d.node(32, 316, 208, 64, "LOG", "Write error.log", "Sanitized Error", "store")
    d.node(284, 316, 208, 64, "ERR", "500 Internal Error", "Failure JSON", "store")
    d.node(540, 316, 224, 64, "OK", "200 / 201 JSON", "Success Response", "external")

    d.arrow([(208, 120), (248, 120)])
    d.arrow([(424, 120), (464, 120)])
    d.arrow([(648, 120), (720, 120)], "NO", label_pos=(684, 106))
    d.arrow([(556, 152), (556, 204)], "YES", label_pos=(580, 178))
    d.arrow([(464, 236), (432, 236)])
    d.arrow([(248, 236), (208, 236)])
    d.arrow([(120, 268), (120, 316)], "NO", label_pos=(96, 292))
    d.arrow([(240, 348), (284, 348)])
    d.arrow([(164, 268), (164, 292), (652, 292), (652, 316)], "YES", role="accent", label_pos=(410, 292))
    d.legend([("external", "HTTP I/O"), ("focal", "Validation Gates"), ("default", "Handler/Svc"), ("store", "Logs & Errors")])
    return d


def build_dash_control_flow_bootstrap() -> EditorialDiagram:
    d = EditorialDiagram("dash-control-flow-bootstrap", "Frontend Bootstrap & Offline Fallback", "Hydration from SQLite/PostgreSQL backend with local seed fallback when offline", 960, 360)
    d.node(32, 148, 156, 68, "MOUNT", "App Mounts", "React SPA", "default")
    d.node(228, 148, 180, 68, "API", "Fetch Bootstrap", "/api/v1/bootstrap", "external")
    d.node(448, 148, 168, 68, "GATE", "Reachable?", "Backend Health", "focal")
    d.node(664, 88, 264, 64, "DB", "Hydrate State", "SQLite / PostgreSQL", "store")
    d.node(664, 212, 264, 64, "SEED", "Offline Seed State", "Show Offline Banner", "default")
    d.node(664, 296, 264, 48, "UI", "Render Active Route", "Dashboard Ready", "focal")

    d.arrow([(188, 182), (228, 182)])
    d.arrow([(408, 182), (448, 182)])
    d.arrow([(616, 168), (640, 168), (640, 120), (664, 120)], "YES", label_pos=(640, 106))
    d.arrow([(616, 196), (640, 196), (640, 244), (664, 244)], "NO", dashed=True, label_pos=(640, 258))
    d.arrow([(928, 120), (944, 120), (944, 320), (928, 320)])
    d.arrow([(796, 276), (796, 296)])
    d.legend([("default", "SPA"), ("external", "API"), ("focal", "Gate & Ready"), ("store", "Persistence")])
    return d


def build_dash_dfd_context() -> EditorialDiagram:
    d = EditorialDiagram("dash-dfd-context", "Project Dashboard Context Diagram (DFD L0)", "Developer and AI agent telemetry flows into and out of project-dashboard", 960, 300)
    d.node(32, 88, 216, 64, "ACTOR", "Developer", "Human Operator", "external")
    d.node(32, 184, 216, 64, "ACTOR", "AI Coding Agent", "CLI Telemetry", "external")
    d.node(368, 132, 248, 72, "SYSTEM", "project-dashboard", "Mission Control", "focal")
    d.node(716, 132, 212, 72, "OUT", "Live Views", "Kanban, Burn, Logs", "default")

    d.arrow([(248, 120), (308, 120), (308, 156), (368, 156)], "UPDATES", label_pos=(308, 106))
    d.arrow([(248, 216), (308, 216), (308, 180), (368, 180)], "TOKENS", role="accent", label_pos=(308, 232))
    d.arrow([(616, 168), (716, 168)], "KPI VIEWS", label_pos=(666, 154))
    d.legend([("external", "Actors"), ("focal", "System"), ("default", "Outputs")])
    return d


def build_dash_dfd_level1() -> EditorialDiagram:
    d = EditorialDiagram("dash-dfd-level1", "Project Dashboard DFD Level 1", "Project/Task, Sync/Calendar, Telemetry, and Analytics engines backed by DbAdapter", 960, 440)
    d.node(32, 92, 176, 64, "ACTOR", "Developer", "Tasks & Sync", "external")
    d.node(32, 272, 176, 64, "ACTOR", "AI Agent", "Token Usage", "external")

    d.node(264, 84, 224, 60, "1.0", "Project & Task", "CRUD & Updates", "default")
    d.node(264, 164, 224, 60, "2.0", "Sync & Calendar", "Team & Meetings", "default")
    d.node(264, 272, 224, 64, "3.0", "Token Telemetry", "Price & Persist", "focal")

    d.node(556, 164, 184, 72, "D1", "SQLite / Postgres", "DbAdapter Store", "store")
    d.node(556, 272, 184, 64, "4.0", "Analytics Engine", "Dual-Budget Burn", "default")
    d.node(788, 272, 140, 64, "KPI", "Burn & KPIs", "To Developer", "external")

    d.arrow([(208, 114), (264, 114)], "TASKS")
    d.arrow([(120, 156), (120, 194), (264, 194)], "SYNC", label_pos=(184, 194))
    d.arrow([(208, 304), (264, 304)], "EVENTS", role="accent")
    d.arrow([(488, 114), (522, 114), (522, 182), (556, 182)])
    d.arrow([(488, 200), (556, 200)], "R/W", label_pos=(522, 186))
    d.arrow([(488, 290), (522, 290), (522, 218), (556, 218)])
    d.arrow([(488, 308), (556, 308)], "METRICS")
    d.arrow([(648, 236), (648, 272)])
    d.arrow([(740, 304), (788, 304)])
    d.legend([("external", "Actors/KPI"), ("default", "Engines"), ("focal", "Telemetry"), ("store", "Database")])
    return d


def build_dash_dfd_telemetry_seq() -> EditorialDiagram:
    d = EditorialDiagram("dash-dfd-telemetry-seq", "Telemetry Ingestion & Pricing Sequence", "Client event -> pricing lookup -> cost calculation -> token_events insert", 960, 440)
    xs = [112, 344, 592, 832]
    d.lifeline(xs[0], 84, 388, "CLIENT", "Client / Agent", "external")
    d.lifeline(xs[1], 84, 388, "API", "POST /telemetry", "default")
    d.lifeline(xs[2], 84, 388, "SVC", "telemetryService", "focal")
    d.lifeline(xs[3], 84, 388, "DB", "DbAdapter", "store")

    d.seq_msg(xs[0], xs[1], 160, "TOKEN PAYLOAD", role="link")
    d.seq_msg(xs[1], xs[2], 192, "validateAndPrice")
    d.seq_msg(xs[2], xs[3], 224, "SELECT PRICING")
    d.seq_msg(xs[3], xs[2], 252, "RATES PER 1M", dashed=True)
    d.seq_self(xs[2], 268, "CALC COST USD", role="accent")
    d.seq_msg(xs[2], xs[3], 316, "INSERT EVENT", role="accent")
    d.seq_msg(xs[3], xs[2], 340, "PERSISTED ROW", dashed=True)
    d.seq_msg(xs[2], xs[1], 360, "201 TOKEN EVENT", dashed=True)
    d.seq_msg(xs[1], xs[0], 380, "JSON RESPONSE", dashed=True)
    d.legend([("external", "Client"), ("default", "API"), ("focal", "Service"), ("store", "Database")])
    return d


def build_dash_hld(slug: str, fe_port: str, be_port: str) -> EditorialDiagram:
    d = EditorialDiagram(slug, f"Project Dashboard HLD (:{fe_port} / :{be_port})", "React SPA, Fastify API, pluggable SQLite/PostgreSQL DbAdapter, and logs", 960, 420)
    d.node(32, 108, 224, 72, "ACTOR", "Developer / Agent", "Browser & CLI", "external")
    d.node(368, 92, 256, 68, "UI", f"Frontend SPA (:{fe_port})", "React + Vite + Tailwind", "focal")
    d.node(368, 204, 256, 68, "API", f"Backend API (:{be_port})", "Node.js + Fastify", "default")

    d.zone(700, 84, 228, 192, "DB ADAPTER LAYER")
    d.node(716, 116, 196, 64, "DB", "SQLite (Default)", "Local File Store", "store")
    d.node(716, 196, 196, 64, "DB", "PostgreSQL", "Optional DATABASE_URL", "store")
    d.node(368, 308, 256, 64, "LOGS", "logs/*.log", "Sanitized Structured Logs", "store")

    d.arrow([(256, 126), (368, 126)], f"HTTP :{fe_port}", role="link", label_pos=(312, 112))
    d.arrow([(144, 180), (144, 238), (368, 238)], "POST TELEMETRY", role="accent", label_pos=(256, 224))
    d.arrow([(496, 160), (496, 204)], "REST /api/v1", label_pos=(548, 182))
    d.arrow([(624, 224), (664, 224), (664, 148), (716, 148)], "SQLITE", label_pos=(664, 134))
    d.arrow([(624, 240), (716, 240)], "POSTGRES")
    d.arrow([(496, 272), (496, 308)], "LOGS", dashed=True, label_pos=(532, 290))
    d.legend([("external", "User/Agent"), ("focal", "Frontend"), ("default", "Backend"), ("store", "DB & Logs")])
    return d


def build_dash_lld_er() -> EditorialDiagram:
    d = EditorialDiagram("dash-lld-er", "Project Dashboard ER Schema (LLD)", "Core tables: PROJECTS, TASKS, TOKEN_EVENTS, MEMBERS, MEETINGS, UPDATES, CHAT, BOARDS", 1040, 560)
    d.table_box(32, 88, 212, "PK", "PROJECTS", ["id, name, repo_path", "branch, tech_stack", "spec_status, progress"], "focal")
    d.table_box(32, 288, 212, "PK/FK", "PROJECT_UPDATES", ["id, project_id (FK)", "author_id, update_type", "summary, commit_ref"], "store")
    d.table_box(320, 88, 212, "PK/FK", "TASKS", ["id, project_id (FK)", "assignee_id (FK)", "title, status, priority"], "default")
    d.table_box(320, 288, 212, "PK/FK", "MEETINGS", ["id, project_id (FK)", "title, scheduled_at", "duration_min, agenda"], "store")
    d.table_box(608, 88, 212, "PK", "MEMBERS", ["id, name, role", "kind, status", "avatar_color"], "external")
    d.table_box(608, 288, 212, "PK/FK", "TOKEN_EVENTS", ["id, project_id, task_id", "member_id, model, tier", "tokens, cost_usd"], "focal")
    d.table_box(848, 88, 164, "PK/FK", "CHAT_MESSAGES", ["id, sender_id", "content, kind", "duration_sec"], "store")
    d.table_box(848, 288, 164, "PK", "TEAM_BOARDS", ["id, name", "subtitle", "member_ids"], "store")

    d.arrow([(138, 208), (138, 288)], "1..N HAS", label_pos=(104, 248))
    d.arrow([(244, 148), (320, 148)], "1..N", label_pos=(282, 134))
    d.arrow([(244, 180), (280, 180), (280, 348), (320, 348)], "1..N", label_pos=(280, 362))
    d.arrow([(608, 148), (532, 148)], "1..N", label_pos=(570, 134))
    d.arrow([(714, 208), (714, 288)], "1..N", label_pos=(740, 248))
    d.arrow([(426, 208), (426, 248), (640, 248), (640, 288)], "1..N TRACKS", role="accent", label_pos=(532, 248))
    d.legend([("focal", "Core Entities"), ("default", "Tasks"), ("external", "Members"), ("store", "Logs & Boards")])
    return d


def build_dash_uml_class() -> EditorialDiagram:
    d = EditorialDiagram("dash-uml-class", "Domain Model UML Class Diagram", "Project, ProjectUpdate, Task, TokenEvent, and DbAdapter interface contract", 1040, 440)
    d.table_box(32, 88, 224, "CLASS", "Project", ["+id, name, repoPath", "+branch, techStack", "+specStatus, progress", "+addUpdate(update)"], "focal")
    d.table_box(320, 88, 212, "CLASS", "ProjectUpdate", ["+id, projectId", "+updateType, summary", "+commitRef, createdAt"], "default")
    d.table_box(564, 88, 212, "CLASS", "Task", ["+id, projectId, title", "+status, priority", "+estimatedTokens", "+move(newStatus)"], "default")
    d.table_box(808, 88, 200, "CLASS", "TokenEvent", ["+id, projectId", "+model, tier, command", "+tokens, costUsd"], "external")
    d.table_box(32, 272, 260, "IFACE", "DbAdapter <<interface>>", ["+query(sql, params)", "+execute(sql, params)", "+transaction(fn) / ping()"], "store")

    d.arrow([(256, 132), (320, 132)], "1 -> *", label_pos=(288, 118))
    d.arrow([(144, 224), (144, 252), (670, 252), (670, 224)], "1 -> *", label_pos=(408, 252))
    d.arrow([(256, 172), (288, 172), (288, 260), (908, 260), (908, 224)], "1 -> *", role="link", label_pos=(600, 260))
    d.legend([("focal", "Aggregate Root"), ("default", "Entities"), ("external", "Telemetry"), ("store", "Interface")])
    return d


def build_dash_uml_kanban_seq() -> EditorialDiagram:
    d = EditorialDiagram("dash-uml-kanban-seq", "Optimistic Kanban Status Update Sequence", "Optimistic UI card move -> PATCH /api/v1/tasks/:id -> SQLite/PG update -> reconcile", 960, 420)
    xs = [112, 352, 592, 832]
    d.lifeline(xs[0], 84, 368, "UI", "ProjectsPage", "focal")
    d.lifeline(xs[1], 84, 368, "CLIENT", "services/api.ts", "default")
    d.lifeline(xs[2], 84, 368, "API", "PATCH /tasks/:id", "default")
    d.lifeline(xs[3], 84, 368, "DB", "DbAdapter", "store")

    d.seq_self(xs[0], 152, "OPTIMISTIC MOVE", role="accent")
    d.seq_msg(xs[0], xs[1], 204, "updateTaskStatus")
    d.seq_msg(xs[1], xs[2], 236, "PATCH {status}", role="link")
    d.seq_msg(xs[2], xs[3], 268, "UPDATE tasks")
    d.seq_msg(xs[3], xs[2], 300, "UPDATED ROW", dashed=True)
    d.seq_msg(xs[2], xs[1], 328, "200 OK TASK", dashed=True)
    d.seq_msg(xs[1], xs[0], 356, "RECONCILE STATE", dashed=True)
    d.legend([("focal", "Kanban UI"), ("default", "API Client/BE"), ("store", "Database")])
    return d


def build_dash_use_cases() -> EditorialDiagram:
    d = EditorialDiagram("dash-use-cases", "Project Dashboard Use Case Boundary", "Developer, Tech Lead, and AI Agent interactions across UC-01 through UC-07", 960, 500)
    d.node(32, 112, 180, 84, "ACTOR", "Developer", "Updates, Kanban, DB", "focal")
    d.node(32, 232, 180, 68, "ACTOR", "Tech Lead", "Attribution & Velocity", "external")
    d.node(32, 344, 180, 68, "ACTOR", "AI Agent", "Telemetry Emitter", "default")

    d.zone(368, 84, 560, 364, "PROJECT-DASHBOARD WORKSPACE")
    ucs = [
        ("UC-01", "Track Project & Post Update"),
        ("UC-02", "Manage Kanban Board & Tasks"),
        ("UC-03", "Log & Monitor Dual-Budget Tokens"),
        ("UC-04", "Schedule Dev Syncs & Reviews"),
        ("UC-05", "Inspect Team & Agent Attribution"),
        ("UC-06", "Analyze Velocity & Telemetry"),
        ("UC-07", "Configure DB Provider & Budgets"),
    ]
    for i, (code, label) in enumerate(ucs):
        d.node(396, 112 + i * 46, 504, 38, code, label, "", "focal" if code == "UC-03" else "default")

    dev_targets = [131, 177, 217, 269, 407]
    for i, uy in enumerate(dev_targets):
        sy = 126 + i * 14
        mx = 228 + i * 16
        d.arrow([(212, sy), (mx, sy), (mx, uy), (396, uy)])
    for i, uy in enumerate((315, 361)):
        sy = 254 + i * 24
        mx = 308 + i * 16
        d.arrow([(212, sy), (mx, sy), (mx, uy), (396, uy)], role="link")
    d.arrow([(212, 378), (344, 378), (344, 229), (396, 229)], "EMIT", role="accent", label_pos=(344, 212))
    d.legend([("focal", "Dev & UC-03"), ("external", "Tech Lead"), ("default", "Agent & UCs")])
    return d


def build_dash_workflow_lifecycle() -> EditorialDiagram:
    d = EditorialDiagram("dash-workflow-lifecycle", "Developer Telemetry & Budget Workflow", "Complexity tier routing, Kanban execution, telemetry logging, and 85% budget alert", 960, 500)
    d.node(32, 92, 176, 64, "START", "Start Work", "Select /projects", "default")
    d.node(248, 92, 188, 64, "GATE", "Task Complexity?", "Route Model Tier", "focal")

    d.node(516, 84, 200, 52, "PRO", "Full-Potential Tier", "Arch / RCA / Sec", "focal")
    d.node(516, 148, 200, 52, "STD", "Standard Tier", "UI & Features", "default")
    d.node(516, 212, 200, 52, "LITE", "Lean-Burn Tier", "Search & Logs", "external")

    d.node(788, 140, 144, 68, "EXEC", "Execute & Move", "Kanban Task", "default")
    d.node(680, 288, 252, 64, "SYNC", "Update & Telemetry", "Commit + Token Event", "default")
    d.node(400, 288, 220, 64, "GATE", "Budget > 85%?", "Threshold Check", "focal")
    d.node(100, 288, 224, 64, "ALERT", "Budget Warning", "Show on /home", "external")
    d.node(100, 388, 224, 64, "STORE", "Synced to DB", "SQLite / PostgreSQL", "store")

    d.arrow([(208, 124), (248, 124)])
    for i, ty in enumerate((110, 174, 238)):
        sy = 108 + i * 16
        dy = 158 + i * 16
        mx1 = 460 + i * 16
        mx2 = 736 + i * 16
        d.arrow([(436, sy), (mx1, sy), (mx1, ty), (516, ty)])
        d.arrow([(716, ty), (mx2, ty), (mx2, dy), (788, dy)])
    d.arrow([(860, 208), (860, 288)])
    d.arrow([(680, 320), (620, 320)])
    d.arrow([(400, 320), (324, 320)], "YES", role="accent", label_pos=(362, 306))
    d.arrow([(212, 352), (212, 388)])
    d.arrow([(510, 352), (510, 420), (324, 420)], "NO", label_pos=(416, 406))
    d.legend([("default", "Step"), ("focal", "Gates & Pro"), ("external", "Lite & Alert"), ("store", "Database")])
    return d


def build_dash_workflow_spec_states() -> EditorialDiagram:
    d = EditorialDiagram("dash-workflow-spec-states", "Spec Status State Machine", "PROTOTYPE -> DRAFT -> IN_REVIEW -> APPROVED lifecycle", 1000, 280)
    d.start_dot(44, 144)
    _h_chain(
        d,
        [
            ("1", "PROTOTYPE", "Sensory UI Demo", "default"),
            ("2", "DRAFT", "Spec Authored", "default"),
            ("3", "IN_REVIEW", "Spec Check Passed", "focal"),
            ("4", "APPROVED", "Developer Sign-Off", "external"),
        ],
        ["UI OK", "CHECK", "APPROVE"],
        x0=76, y0=108, w=172, h=72, gap=56,
    )
    d.arrow([(51, 144), (76, 144)])
    d.end_dot(964, 144)
    d.arrow([(932, 144), (955, 144)])
    d.legend([("default", "Authoring"), ("focal", "Review Gate"), ("external", "Locked")])
    return d


# ---------------------------------------------------------------------------
# 8. Tests, CA Skills Guide, Features README, SDLC README
# ---------------------------------------------------------------------------
def build_tests_pyramid() -> EditorialDiagram:
    d = EditorialDiagram("tests-pyramid-harness", "AC-Bound Testing Pyramid & Gate Harness", "Approved AC binding across Unit, Integration, and E2E into logs/test.log", 960, 440)
    d.node(32, 168, 212, 72, "SPEC", "Approved ACs", "AC-FEAT###-##", "focal")

    d.zone(324, 84, 272, 276, "TEST PYRAMID TIERS")
    d.node(344, 116, 232, 64, "60-70%", "Unit Tests", "tests/unit/", "default")
    d.node(344, 196, 232, 64, "20-30%", "Integration Tests", "tests/integration/", "default")
    d.node(344, 276, 232, 64, "10%", "End-to-End Tests", "tests/e2e/", "external")

    d.zone(676, 84, 252, 276, "RUNNER & AUDIT GATE")
    d.node(696, 136, 212, 72, "RUN", "Test Suite Runner", "Vitest / Jest / PyTest", "focal")
    d.node(696, 248, 212, 72, "LOGS", "Gate & Audit Report", "logs/test.log", "store")

    for i, ty in enumerate((148, 228, 308)):
        sy = 188 + i * 16
        dy = 156 + i * 16
        mx1 = 268 + i * 18
        mx2 = 620 + i * 18
        d.arrow([(244, sy), (mx1, sy), (mx1, ty), (344, ty)], "AC" if i == 0 else "", label_pos=(268, 132))
        d.arrow([(576, ty), (mx2, ty), (mx2, dy), (696, dy)])
    d.arrow([(802, 208), (802, 248)], "PIPE", label_pos=(830, 228))
    d.legend([("focal", "AC & Runner"), ("default", "Unit/Int"), ("external", "E2E"), ("store", "Audit Log")])
    return d


def build_ca_skills_workflow() -> EditorialDiagram:
    d = EditorialDiagram("ca-skills-workflow", "CA Skills Guide Auto-Detection & Upgrade", "Repository signal detection routing into Vibe, SDLC, or ADLC mode with upgrades", 960, 400)
    d.node(32, 168, 176, 68, "REPO", "Target Repo", "Codebase Signals", "default")
    d.node(248, 164, 196, 76, "AUTO", "activate.py --mode", "Signal Detector", "focal")
    d.node(556, 80, 260, 56, "REUSE", "Reuse Recorded Mode", ".adlc-sdlc-vibe.json", "store")
    d.node(556, 152, 260, 56, "ADLC", "ADLC Mode", "32 cmds / 27 skills", "focal")
    d.node(556, 224, 260, 56, "SDLC", "SDLC Mode", "17 cmds / 23 skills", "external")
    d.node(556, 296, 260, 56, "VIBE", "Vibe Mode", "9 cmds / 16 skills", "default")

    d.arrow([(208, 202), (248, 202)])
    specs = [(180, 468, 108, "EXISTS", "muted", 94), (194, 488, 180, "AI/ML", "accent", 166), (208, 508, 252, "BACKEND", "link", 266), (222, 528, 324, "UI-ONLY", "muted", 338)]
    for sy, mx, ty, lbl, role, ly in specs:
        d.arrow([(444, sy), (mx, sy), (mx, ty), (556, ty)], lbl, role=role, label_pos=(mx, ly))
    d.arrow([(816, 324), (860, 324), (860, 260), (816, 260)], "UPGRADE", label_pos=(898, 292))
    d.arrow([(816, 240), (896, 240), (896, 180), (816, 180)], "UPGRADE", role="accent", label_pos=(898, 210))
    d.legend([("default", "Repo / Vibe"), ("focal", "Detector & ADLC"), ("external", "SDLC"), ("store", "Recorded")])
    return d


def build_features_format_selection() -> EditorialDiagram:
    d = EditorialDiagram("features-format-selection", "Feature Spec Format & Tier Selection", "User choice or auto-tier routing between Flat, Modular Single, and Module Folder", 960, 380)
    d.node(32, 156, 180, 68, "START", "New Feature Spec", "/plan or /spec-check", "default")
    d.node(252, 156, 176, 68, "GATE", "Format Choice?", "Explicit vs Auto", "focal")
    d.node(512, 88, 256, 60, "USER", "Follow User Choice", "Explicit Format", "external")
    d.node(484, 196, 172, 64, "TIER", "Evaluate Tier?", "File Count Scope", "focal")
    d.node(736, 152, 196, 56, "FLAT", "Flat Format", "NNN-name.md", "default")
    d.node(736, 220, 196, 56, "MOD-1", "Modular Single", "NNN-name/", "default")
    d.node(736, 288, 196, 56, "MOD-G", "Module Folder", "<mod>/NNN-name/", "store")

    d.arrow([(212, 190), (252, 190)])
    d.arrow([(428, 174), (464, 174), (464, 118), (512, 118)], "EXPLICIT", label_pos=(464, 102))
    d.arrow([(428, 206), (456, 206), (456, 228), (484, 228)], "AUTO", label_pos=(456, 246))
    for i, (ty, lbl) in enumerate([(180, "TIER 1-2"), (248, "TIER 3"), (316, "GROUPED")]):
        sy = 212 + i * 16
        mx = 680 + i * 16
        d.arrow([(656, sy), (mx, sy), (mx, ty), (736, ty)], lbl, label_pos=(mx - 12 if i == 2 else mx, ty - 14))
    d.legend([("default", "Spec Formats"), ("focal", "Decision Gates"), ("external", "User Override"), ("store", "Grouped")])
    return d


def build_features_tdd_loop() -> EditorialDiagram:
    d = EditorialDiagram("features-tdd-loop", "Spec-Driven TDD Red-Green-Refactor Loop", "Spec implementation stage, verification/review stage, and release audit gate", 960, 420)
    d.zone(32, 84, 896, 116, "STAGE 1: SPEC IMPLEMENTATION (RED -> GREEN)")
    d.node(52, 116, 228, 68, "1. SPEC", "Select Spec", "Approved FEAT-###", "default")
    d.node(364, 116, 228, 68, "2. RED", "Write Failing Tests", "Verify AC Contract", "focal")
    d.node(676, 116, 228, 68, "3. GREEN", "Minimal Code", "Pass All Tests", "default")
    d.arrow([(280, 150), (364, 150)], "CONTRACT", label_pos=(322, 136))
    d.arrow([(592, 150), (676, 150)], "FAILING", role="accent", label_pos=(634, 136))

    d.zone(32, 220, 896, 124, "STAGE 2: VERIFICATION, REVIEW & RELEASE")
    d.node(52, 252, 176, 68, "4. CLEAN", "Refactor Code", "Clean Architecture", "default")
    d.node(264, 252, 176, 68, "5. DOCS", "Update Docs", "Living Trackers", "store")
    d.node(476, 252, 168, 68, "GATE", "Next Spec?", "Loop or Finish", "focal")
    d.node(720, 252, 184, 68, "6. SHIP", "Release Audit", "/release-check", "external")

    d.arrow([(790, 184), (790, 208), (140, 208), (140, 252)], "PASS ALL", label_pos=(460, 208))
    d.arrow([(228, 286), (264, 286)])
    d.arrow([(440, 286), (476, 286)])
    d.arrow([(644, 286), (720, 286)], "NO: DONE", label_pos=(682, 272))
    d.arrow([(560, 320), (560, 360), (20, 360), (20, 150), (52, 150)], "YES: NEXT", role="accent", label_pos=(290, 360))
    d.legend([("default", "Build/Refactor"), ("focal", "Red & Loop"), ("store", "Docs"), ("external", "Release")])
    return d


def build_features_spec_states() -> EditorialDiagram:
    d = EditorialDiagram("features-spec-states", "Feature Spec Status Lifecycle", "PROTOTYPE / DRAFT -> IN_REVIEW -> APPROVED -> SUPERSEDED or DEPRECATED", 960, 360)
    d.start_dot(44, 128)
    d.node(76, 92, 156, 68, "STATE", "PROTOTYPE", "Sensory UI Demo", "default")
    d.node(292, 92, 156, 68, "STATE", "DRAFT", "Author Spec", "default")
    d.node(508, 92, 164, 68, "STATE", "IN_REVIEW", "Submit Review", "focal")
    d.node(508, 208, 164, 68, "STATE", "APPROVED", "Human Approval", "focal")
    d.node(724, 152, 172, 60, "END", "SUPERSEDED", "Newer Spec", "external")
    d.node(724, 240, 172, 60, "END", "DEPRECATED", "Retired Spec", "store")
    d.end_dot(928, 182)
    d.end_dot(928, 270)

    d.arrow([(51, 128), (76, 128)])
    d.arrow([(232, 126), (292, 126)], "FORMAL", label_pos=(262, 112))
    d.arrow([(448, 126), (508, 126)], "SUBMIT", label_pos=(478, 112))
    d.arrow([(590, 92), (590, 72), (370, 72), (370, 92)], "REVISE", label_pos=(480, 72))
    d.arrow([(590, 160), (590, 208)], "APPROVE", role="accent", label_pos=(628, 184))
    d.arrow([(672, 228), (692, 228), (692, 182), (724, 182)])
    d.arrow([(672, 252), (708, 252), (708, 270), (724, 270)])
    d.arrow([(896, 182), (919, 182)])
    d.arrow([(896, 270), (919, 270)])
    d.legend([("default", "Drafting"), ("focal", "Review & Lock"), ("external", "Superseded"), ("store", "Deprecated")])
    return d


def build_sdlc_readme_pipeline() -> EditorialDiagram:
    d = EditorialDiagram("sdlc-readme-pipeline", "SDLC 1-in-2 Single Workflow Pipeline", "Stage A Discovery & Sensory Demo -> Stage B Formal Spec Lock, TDD & Release", 1040, 440)
    d.zone(32, 84, 976, 136, "STAGE A: DISCOVERY & FRONTEND SENSORY DEMO")
    d.node(52, 116, 176, 68, "1A", "Product & Plan", "CAP-### / plan.md", "default")
    d.node(256, 116, 176, 68, "1B", "System Arch", "HLD/LLD / design.md", "default")
    d.node(460, 116, 144, 68, "GATE", "Design OK?", "Human Sign-Off", "focal")
    d.node(648, 116, 172, 68, "2A", "Scaffold UI", "PROTOTYPE -> DRAFT", "default")
    d.node(848, 116, 144, 68, "2B", "Demo :3000", "Tune Vibe", "external")

    d.zone(32, 244, 976, 136, "STAGE B: FORMAL SPEC LOCK, TDD & RELEASE")
    d.node(52, 276, 168, 68, "3A", "Lock Spec", "APPROVED", "focal")
    d.node(248, 276, 168, 68, "3B", "RED Tests", "/testing-ca-agent", "default")
    d.node(444, 276, 168, 68, "3C", "GREEN Code", "/tdd + /implement", "default")
    d.node(640, 276, 168, 68, "4A", "Review & SAST", "/review /security", "default")
    d.node(836, 276, 156, 68, "4B", "Prod Ship", "/release-check", "external")

    d.arrow([(228, 150), (256, 150)])
    d.arrow([(432, 150), (460, 150)])
    d.arrow([(604, 150), (648, 150)], "YES", label_pos=(626, 136))
    d.arrow([(820, 150), (848, 150)])
    d.arrow([(920, 184), (920, 232), (136, 232), (136, 276)], "UI SIGNED OFF", role="accent", label_pos=(520, 232))
    d.arrow([(220, 310), (248, 310)])
    d.arrow([(416, 310), (444, 310)])
    d.arrow([(612, 310), (640, 310)])
    d.arrow([(808, 310), (836, 310)])
    d.legend([("default", "Stage Step"), ("focal", "Design & Spec Lock"), ("external", "Demo & Ship")])
    return d


def build_sdlc_readme_traceability() -> EditorialDiagram:
    d = EditorialDiagram("sdlc-readme-traceability", "End-to-End Traceability Chain", "CAP-001 -> REQ-002 -> FEAT-002 -> AC-FEAT002-01 -> TEST -> Production Code", 1220, 280)
    _h_chain(
        d,
        [
            ("CAP", "Capability", "CAP-001 Lifecycle", "default"),
            ("REQ", "Requirement", "REQ-002 Service", "default"),
            ("FEAT", "Feature Spec", "FEAT-002 Admission", "focal"),
            ("AC", "Acceptance", "AC-FEAT002-01", "focal"),
            ("TEST", "Auto Test", "TEST-FEAT002-01", "external"),
            ("CODE", "Prod Code", "enroll.ts", "store"),
        ],
        ["SPLIT", "SPEC", "ENFORCE", "VERIFY", "PASS"],
        x0=24, y0=108, w=152, h=72, gap=52,
    )
    d.legend([("default", "Intent"), ("focal", "Spec & AC"), ("external", "Test"), ("store", "Code")])
    return d


def build_sdlc_readme_anatomy() -> EditorialDiagram:
    d = EditorialDiagram("sdlc-readme-anatomy", "SDLC Framework Repository Anatomy", "Five core directories governing directives, assets, specs, tests, and logs", 960, 340)
    d.zone(32, 84, 896, 196, "SDLC-FRAMEWORK/")
    d.node(52, 116, 260, 68, "ROOT", "Master Directives", "AGENTS / GEMINI / CLAUDE", "focal")
    d.node(348, 116, 260, 68, "STORE", ".agents/ Canonical", "17 Cmds / 23 Skills", "focal")
    d.node(644, 116, 260, 68, "DOCS", "docs/ Living Specs", "Plan, Spec, ADRs", "default")
    d.node(196, 200, 260, 68, "TESTS", "tests/ Harness", "Unit, Int & E2E", "external")
    d.node(500, 200, 260, 68, "LOGS", "logs/ Audit Dir", "Redacted Runtime Logs", "store")
    d.legend([("focal", "Core Directives"), ("default", "Specs"), ("external", "Tests"), ("store", "Logs")])
    return d


# ---------------------------------------------------------------------------
# Build all 52 unique diagrams
# ---------------------------------------------------------------------------
def build_all() -> list[EditorialDiagram]:
    return [
        build_cmd_lifecycle("cmd-lifecycle-adlc", include_team=True),
        build_cmd_lifecycle("cmd-lifecycle-sdlc", include_team=False),
        build_cmd_execution_pipeline(),
        build_agents_portability("agents-portability-adlc", "32 *-ca-agent.md", "22 Reusable Skills"),
        build_agents_portability("agents-portability-sdlc", "17 *-ca-agent.md", "18 Reusable Skills"),
        build_agents_discovery("agents-discovery-17", "Displays All 17 Cmds"),
        build_agents_discovery("agents-discovery-9", "Displays 9 Optional Cmds"),
        build_adr_lifecycle(),
        build_design_breakpoints(),
        build_domains_hierarchy(),
        build_error_tracker(),
        build_granular_workflow("granular-workflow-adlc", "17", "4300", "/spec-check -> APR-###", "/testing -> /tdd", "/security-audit & /release"),
        build_granular_workflow("granular-workflow-sdlc", "17", "4200", "/spec-check -> APR-###", "/testing -> /tdd", "/security-audit & /release"),
        build_granular_workflow("granular-workflow-vibe", "17", "4400", "/verify -> APR-###", "/verify -> /implement", "/security-audit & /verify"),
        build_sysarch_hld(),
        build_sysarch_sequence(),
        build_sysarch_circuit_breaker(),
        build_activation_guide("guide-activation-adlc", "18 Cmds + 14-Team Ecosystem"),
        build_activation_guide("guide-activation-standard", "17 Cmds + Skills Ready"),
        build_guide_steps_5(
            "guide-rms-adlc",
            "Retail Management System (ADLC Steps 0-9)",
            "End-to-end RMS workflow with 14-team orchestration and POS UI demo",
            [
                ("STEP 0", "Activate & Guide", "/activate-ca-agent + /team-14-ca-agent", "default"),
                ("1-2", "Retail Discovery & Tax/RBAC", "/plan-ca-agent + /team-2 + /team-12", "default"),
                ("3-4", "POS UI Demo & Kanban", "/run-ca-agent + /team-3 -> /task", "focal"),
                ("5", "Lock FEAT-001 & Stock TDD", "/spec-check -> /tdd -> /implement", "focal"),
                ("6-9", "Test, Sec, Review & Care", "/team-5 -> ... -> /team-10", "external"),
            ],
            ["", "", "", ""],
        ),
        build_guide_steps_5(
            "guide-rms-sdlc",
            "Retail Management System (SDLC Steps 0-9)",
            "End-to-end RMS workflow from activation through POS UI demo and TDD",
            [
                ("STEP 0", "Activate & Guide", "/activate-ca-agent", "default"),
                ("1-2", "Retail Discovery & Tax/RBAC", "/plan-ca-agent", "default"),
                ("3-4", "POS UI Demo & Kanban", "/run-ca-agent -> /task-ca-agent", "focal"),
                ("5", "Lock FEAT-001 & Stock TDD", "/spec-check -> /tdd -> /implement", "focal"),
                ("6-9", "Test, Sec, Review & Care", "/team-5 -> ... -> /team-10", "external"),
            ],
            ["", "", "", ""],
        ),
        build_guide_steps_5(
            "guide-sms-adlc",
            "School Management System (ADLC Workflow)",
            "Team ecosystem setup, UI demo sign-off, spec lock, and TDD ship",
            [
                ("STEP 0", "Setup & Mission Control", "/team-ecosystem + /dashboard", "default"),
                ("1-2", "Plan & Design (HLD + RBAC)", "/plan-ca-agent + /task-ca-agent", "default"),
                ("3", "Clickable UI Demo (:3000)", "/implement + /run-ca-agent", "focal"),
                ("4", "Lock Spec & TDD Cycle", "/spec-check -> /testing -> /tdd", "focal"),
                ("5-7", "Audit, Ship & 24/7 Care", "/review -> /verify -> /release", "external"),
            ],
            ["", "", "SIGN-OFF", ""],
        ),
        build_guide_steps_5(
            "guide-sms-sdlc",
            "School Management System (SDLC Workflow)",
            "Activation, Mission Control, UI demo sign-off, spec lock, and TDD ship",
            [
                ("STEP 0", "Setup & Mission Control", "/activate + /dashboard-ca-agent", "default"),
                ("1-2", "Plan & Design (HLD + RBAC)", "/plan-ca-agent + /task-ca-agent", "default"),
                ("3", "Clickable UI Demo (:3000)", "/implement + /run-ca-agent", "focal"),
                ("4", "Lock Spec & TDD Cycle", "/spec-check -> /testing -> /tdd", "focal"),
                ("5-7", "Audit, Ship & 24/7 Care", "/review -> /verify -> /release", "external"),
            ],
            ["", "", "SIGN-OFF", ""],
        ),
        build_production_guide("guide-production-universal", "APPROVED Spec + TDD", "/review & /release-check"),
        build_production_guide("guide-production-vibe", "Flat Note + TDD", "/review & /verify-ca-agent"),
        build_team_orchestration(),
        build_team_14_topology(),
        build_token_opt("guide-token-opt-4300", "4300"),
        build_token_opt("guide-token-opt-4200", "4200"),
        build_token_opt("guide-token-opt-4400", "4400"),
        build_dash_control_flow_api(),
        build_dash_control_flow_bootstrap(),
        build_dash_dfd_context(),
        build_dash_dfd_level1(),
        build_dash_dfd_telemetry_seq(),
        build_dash_hld("dash-hld-adlc", "4300", "4100"),
        build_dash_hld("dash-hld-sdlc", "4200", "4000"),
        build_dash_hld("dash-hld-vibe", "4400", "4002"),
        build_dash_lld_er(),
        build_dash_uml_class(),
        build_dash_uml_kanban_seq(),
        build_dash_use_cases(),
        build_dash_workflow_lifecycle(),
        build_dash_workflow_spec_states(),
        build_tests_pyramid(),
        build_ca_skills_workflow(),
        build_features_format_selection(),
        build_features_tdd_loop(),
        build_features_spec_states(),
        build_sdlc_readme_pipeline(),
        build_sdlc_readme_traceability(),
        build_sdlc_readme_anatomy(),
    ]


def write_gallery(diagrams: list[EditorialDiagram], out_dir: Path) -> None:
    cards = []
    for diag in diagrams:
        svg = diag.render()
        (out_dir / f"{diag.slug}.svg").write_text(svg, encoding="utf-8")
        cards.append(
            f'<section class="card">\n'
            f'  <div class="meta"><span>{escape(diag.slug)}.svg</span></div>\n'
            f'  <div class="svg-wrap">\n{svg}  </div>\n'
            f'</section>'
        )

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Agentic-SDD-Vibe — Converted Editorial Diagrams ({len(diagrams)})</title>
  <style>
    :root {{ --paper:{PAPER}; --ink:{INK}; --muted:{MUTED}; --rule:{RULE}; }}
    body {{ margin:0; padding:32px; background:var(--paper); color:var(--ink); font-family:{SANS_FONT}; }}
    header {{ max-width:1120px; margin:0 auto 24px; border-bottom:1px solid var(--rule); padding-bottom:16px; }}
    h1 {{ font-family:{SERIF_FONT}; font-size:32px; font-weight:400; margin:0 0 6px; }}
    .sub {{ font-family:{MONO_FONT}; font-size:12px; color:var(--muted); }}
    .grid {{ max-width:1120px; margin:0 auto; display:grid; gap:24px; }}
    .card {{ background:#ffffff; border:1px solid var(--rule); border-radius:6px; padding:16px; }}
    .meta {{ font-family:{MONO_FONT}; font-size:11px; color:var(--muted); margin-bottom:10px; }}
    .svg-wrap {{ overflow-x:auto; }}
  </style>
</head>
<body>
  <header>
    <h1>Converted Editorial 2D Diagrams ({len(diagrams)})</h1>
    <div class="sub">All Mermaid diagrams converted to diagram-design editorial 2D SVGs (zero Mermaid, zero shadows)</div>
  </header>
  <main class="grid">
    {"".join(cards)}
  </main>
</body>
</html>
"""
    (out_dir / "gallery-converted.html").write_text(html, encoding="utf-8")


def main() -> None:
    diagrams = build_all()
    targets = [
        REPO_ROOT / "docs" / "diagrams",
        REPO_ROOT / "adlc-framework" / "docs" / "diagrams",
        REPO_ROOT / "sdlc-framework" / "docs" / "diagrams",
        REPO_ROOT / "vibe-code-framework" / "docs" / "diagrams",
    ]
    for t in targets:
        t.mkdir(parents=True, exist_ok=True)
        write_gallery(diagrams, t)

    # Also write ca-skills-workflow.svg into ca-skills-guide/docs/diagrams/
    ca_dir = REPO_ROOT / "ca-skills-guide" / "docs" / "diagrams"
    ca_dir.mkdir(parents=True, exist_ok=True)
    ca_diag = build_ca_skills_workflow()
    (ca_dir / f"{ca_diag.slug}.svg").write_text(ca_diag.render(), encoding="utf-8")

    print(f"Generated {len(diagrams)} editorial 2D SVGs + gallery-converted.html across {len(targets)} targets + ca-skills-guide.")


if __name__ == "__main__":
    main()
