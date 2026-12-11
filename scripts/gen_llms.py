#!/usr/bin/env python3
"""Собрать llms.txt (индекс) и llms-full.txt (весь корпус) после mkdocs build.

Запускается из CI: python3 scripts/gen_llms.py <site_dir>.
Читает nav из mkdocs.yml и англоязычные исходники (*.en.md) — ассистенты
провайдеров читают документацию по-английски; русские страницы остаются
на сайте для людей. Только stdlib, без лишних зависимостей в сборке.
"""
import re, sys, pathlib

site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
root = pathlib.Path(__file__).resolve().parent.parent
docs = root / "docs"
SITE_URL = "https://docs.smproxy.io"
BLURB = ("Documentation for SMProxy — a VPN client for VLESS, Reality, VMess, Trojan, "
         "Shadowsocks, WireGuard/AmneziaWG, Hysteria 2, TUIC v5, AnyTLS, NaiveProxy, Mieru, Sudoku, Snell 6, TrustTunnel, ShadowQUIC, Hysteria 2 Gecko, SOCKS and HTTP/HTTPS proxies on iOS, iPadOS, macOS, Apple TV, Android, "
         "Android TV, Windows and Linux. Covers provider integration (subscription "
         "formats, HTTP headers, deep links, routing profiles) and every app setting. "
         "Russian pages live at the same paths without the /en/ prefix.")

# nav из mkdocs.yml: "      - Title: path.md" под заголовками групп.
nav_text = (root / "mkdocs.yml").read_text(encoding="utf-8").split("\nnav:", 1)[1]
groups, cur = [], None
for line in nav_text.split("\n"):
    if not line.strip() or line.strip().startswith("#"): continue
    if re.match(r"^  - .+:\s*$", line):
        cur = (line.strip()[2:-1], []); groups.append(cur)
    elif (m := re.match(r"^\s+- (.+?):\s*(\S+\.md)\s*$", line)) and cur is not None:
        cur[1].append((m.group(1), m.group(2)))
    elif (m := re.match(r"^  - (.+?):\s*(\S+\.md)\s*$", line)):
        groups.append((None, [(m.group(1), m.group(2))])); cur = None

def source_of(rel):
    p = docs / rel.replace(".md", ".en.md")
    return p if p.exists() else docs / rel

def first_line(text):
    """Первый ОСМЫСЛЕННЫЙ абзац: не заголовок, не таблица, не код, не список."""
    fence = False
    for ln in text.split("\n"):
        if ln.strip().startswith("```"): fence = not fence; continue
        if fence: continue
        ln = ln.strip()
        if not ln or ln.startswith(("#", "|", ">", "-", "*", "1.")): continue
        ln = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", ln)      # ссылки → текст
        ln = re.sub(r"[*`]", "", ln).strip()
        if len(ln) < 25: continue
        return (ln[:157] + "…") if len(ln) > 160 else ln
    return ""

index = [f"# SMProxy documentation", "", f"> {BLURB}", ""]
full = ["# SMProxy — full documentation", ""]
for title, pages in groups:
    if title: index.append(f"## {title}"); index.append("")
    for name, rel in pages:
        src = source_of(rel)
        if not src.exists(): continue
        text = src.read_text(encoding="utf-8")
        if text.startswith("---\n"):
            text = text.split("---\n", 2)[2].lstrip()
        route = rel[:-3]
        route = route.removesuffix("index").rstrip("/") if route.endswith("index") else route
        url = f"{SITE_URL}/en/{route + '/' if route else ''}"
        desc = first_line(text)
        index.append(f"- [{name}]({url}){': ' + desc if desc else ''}")
        full += [f"## {name}", "", f"Source: {url}", "", text.split("\n", 1)[-1].strip(), "", "---", ""]
    index.append("")

(site / "llms.txt").write_text("\n".join(index).rstrip() + "\n", encoding="utf-8")
(site / "llms-full.txt").write_text("\n".join(full).rstrip() + "\n", encoding="utf-8")
print(f"llms.txt: {sum(len(p) for _, p in groups)} страниц; llms-full.txt: {(site/'llms-full.txt').stat().st_size//1024} КБ")
