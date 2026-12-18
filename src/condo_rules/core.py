"""Core: match condominium incidents to rules, estimate fine exposure."""
import html

AGENT = "ara1522"
PORT = 15220

def demo_input():
    return {
        "rules": [
            {"topic": "noise", "fine": 300, "warnings_before_fine": 1, "severity": 3},
            {"topic": "parking", "fine": 200, "warnings_before_fine": 0, "severity": 2},
            {"topic": "pets", "fine": 150, "warnings_before_fine": 2, "severity": 1},
        ],
        "incidents": [
            {"topic": "noise", "count": 2},
            {"topic": "parking", "count": 1},
            {"topic": "pool", "count": 3},
        ],
    }

def analyze(data):
    if not isinstance(data, dict) or not data.get("incidents"):
        raise ValueError("no incidents")
    rules = {str(r.get("topic", "")).strip().lower(): r for r in data.get("rules", [])}
    items, warnings = [], []
    def warn(code):
        if code not in warnings:
            warnings.append(code)
    fineable_total, estimated, risk = 0, 0.0, 0.0
    for inc in data["incidents"]:
        topic = str(inc.get("topic", "")).strip().lower() or "?"
        count = max(0, int(inc.get("count", 0)))
        rule = rules.get(topic)
        if rule is None:
            warn("unknown_topic")
            items.append({"title": topic, "detail": f"{count} incident(s) · no matching rule entered",
                          "status": "unknown_s", "value": 30})
            risk += count * 4
            continue
        fine = float(rule.get("fine", 0))
        free = max(0, int(rule.get("warnings_before_fine", 0)))
        severity = min(5, max(1, float(rule.get("severity", 1))))
        fineable = max(0, count - free)
        amount = fineable * fine
        fineable_total += fineable
        estimated += amount
        risk += severity * count * 6
        if count > 1:
            warn("repeat_incident")
        if fineable > 0:
            status = "fine_s"
        elif count > 0:
            status = "warning_s"
        else:
            status = "ok_s"
        items.append({"title": topic,
                      "detail": f"{count} incident(s) · {free} warning(s) before fine · {fineable} fineable · estimated {amount:.2f}",
                      "status": status, "value": min(100, amount / 3) if amount else 15})
    if estimated > 0:
        warn("check_bylaws")
        warn("appeal_window")
    risk = round(min(100.0, risk), 1)
    score = round(max(0.0, 100 - risk), 1)
    return {"agent": AGENT, "score": score,
            "metrics": [{"label": "rules", "value": len(rules)},
                        {"label": "incidents", "value": sum(max(0, int(i.get("count", 0))) for i in data["incidents"])},
                        {"label": "fineable", "value": fineable_total},
                        {"label": "estimated_fines", "value": round(estimated, 2)},
                        {"label": "risk", "value": risk}],
            "items": items, "warnings": warnings,
            "steps": ["read_bylaws", "document_facts", "talk_admin", "appeal_in_writing"]}

def grafico_svg(result):
    h = 90 + len(result["items"]) * 46
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" role="img" aria-label="ARA 1522 chart">'
             f'<rect width="900" height="{h}" fill="#0b0d12"/>'
             '<text x="36" y="48" fill="#f4f1ea" font-family="sans-serif" font-size="28" font-weight="bold">ARA 1522 — Condominium Rules Guide</text>']
    for i, it in enumerate(result["items"]):
        y = 78 + i * 46
        w = max(4, int(it["value"] * 4.2))
        title = html.escape(it["title"][:34])
        parts.append(f'<text x="36" y="{y+17}" fill="#cfc8b8" font-family="sans-serif" font-size="17">{title}</text>'
                     f'<rect x="380" y="{y}" width="{w}" height="22" rx="11" fill="#fbbf24"/>'
                     f'<text x="{392+w}" y="{y+17}" fill="#f4f1ea" font-family="sans-serif" font-size="17">{it["value"]:.0f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
