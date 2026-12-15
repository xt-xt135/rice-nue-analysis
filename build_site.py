#!/usr/bin/env python3
"""Build a static documentation site from the repo's Markdown files.

Reads a manifest of Markdown documents, converts them to HTML with the
`markdown` package (tables, fenced code, toc extensions), and emits a single
self-contained index.html with a fixed sidebar navigation. No external CDN
dependencies: styles and scripts are inline, so it works offline / in GitHub Pages.
"""

import os
import html
import markdown

REPO = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(REPO, "docs")

# (nav label, relative path from repo root, icon tag)
DOCS = [
    ("项目总览", "README.md", "home"),
    ("技能 · SKILL.md", "skill/SKILL.md", "tool"),
    ("技能 · 工作流细节", "skill/references/workflow-details.md", "ref"),
    ("技能 · 软件与工具", "skill/references/software-and-tools.md", "ref"),
    ("技能 · Protocol与文献", "skill/references/protocols-and-literature.md", "ref"),
    ("案例 · 文献分析报告", "case-study/reports/01_文献分析报告.md", "report"),
    ("案例 · 可复现性评估", "case-study/reports/02_可复现性评估.md", "report"),
    ("案例 · 复现方案", "case-study/reproduction/README.md", "code"),
    ("案例 · 参数记录", "case-study/reproduction/参数记录.md", "code"),
    ("案例 · 可靠性验证方案", "case-study/verification/可靠性验证方案.md", "check"),
]

MD = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])


def convert(path):
    with open(os.path.join(REPO, path), encoding="utf-8") as f:
        text = f.read()
    MD.reset()
    return MD.convert(text)


def slug(i):
    return f"doc-{i}"


def build():
    sections = []
    nav_items = []
    for i, (label, path, icon) in enumerate(DOCS):
        body = convert(path)
        sid = slug(i)
        nav_items.append(
            f'<a class="nav-item" href="#{sid}" onclick="setActive(this)">'
            f'<span class="nav-dot nav-{icon}"></span>{html.escape(label)}</a>'
        )
        sections.append(
            f'<section class="doc" id="{sid}">'
            f'<div class="doc-label">{html.escape(path)}</div>'
            f'<article class="markdown-body">{body}</article>'
            f'</section>'
        )

    os.makedirs(OUT_DIR, exist_ok=True)
    page = HTML_TPL.replace("__NAV__", "\n".join(nav_items))
    page = page.replace("__SECTIONS__", "\n".join(sections))
    page = page.replace("__COUNT__", str(len(DOCS)))
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Built docs/index.html with {len(DOCS)} sections ({len(page)} bytes)")


HTML_TPL = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rice NUE Research Kit · 文档站</title>
<style>
:root{
  --bg:#f7f8fa; --panel:#ffffff; --ink:#1f2329; --muted:#6b7280;
  --line:#e5e7eb; --accent:#2563eb; --accent-soft:#eff4ff;
  --code-bg:#f3f4f6; --green:#16a34a; --amber:#d97706; --purple:#7c3aed;
  --red:#dc2626; --teal:#0d9488;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  background:var(--bg);color:var(--ink);line-height:1.75;font-size:15px}
.layout{display:flex;min-height:100vh}
.sidebar{width:260px;flex:0 0 260px;background:var(--panel);border-right:1px solid var(--line);
  position:sticky;top:0;height:100vh;overflow-y:auto;padding:24px 0}
.brand{padding:0 22px 18px;border-bottom:1px solid var(--line);margin-bottom:12px}
.brand h1{font-size:17px;margin:0 0 6px;font-weight:600}
.brand a{color:var(--accent);text-decoration:none;font-size:12px;word-break:break-all}
.brand p{margin:8px 0 0;font-size:12px;color:var(--muted)}
.nav-title{padding:10px 22px 6px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.nav-item{display:flex;align-items:center;gap:9px;padding:9px 22px;color:var(--ink);text-decoration:none;
  font-size:13.5px;border-left:3px solid transparent;transition:background .15s}
.nav-item:hover{background:var(--accent-soft)}
.nav-item.active{background:var(--accent-soft);border-left-color:var(--accent);color:var(--accent);font-weight:600}
.nav-dot{width:8px;height:8px;border-radius:50%;flex:0 0 8px;background:var(--muted)}
.nav-home{background:var(--accent)} .nav-tool{background:var(--green)}
.nav-ref{background:var(--teal)} .nav-report{background:var(--purple)}
.nav-code{background:var(--amber)} .nav-check{background:var(--red)}
.main{flex:1;min-width:0;padding:0 0 80px}
.topbar{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.92);backdrop-filter:blur(6px);
  border-bottom:1px solid var(--line);padding:14px 40px;display:flex;justify-content:space-between;align-items:center}
.topbar .t{font-size:14px;font-weight:600}
.topbar .s{font-size:12px;color:var(--muted)}
.wrap{max-width:900px;margin:0 auto;padding:0 40px}
.doc{padding-top:36px;scroll-margin-top:64px}
.doc-label{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;color:var(--muted);
  background:var(--code-bg);display:inline-block;padding:3px 9px;border-radius:5px;margin-bottom:14px}
.markdown-body{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:26px 30px}
.markdown-body h1{font-size:24px;margin:0 0 16px;padding-bottom:12px;border-bottom:2px solid var(--accent)}
.markdown-body h2{font-size:19px;margin:26px 0 12px;padding-left:11px;border-left:4px solid var(--accent)}
.markdown-body h3{font-size:16px;margin:20px 0 8px;color:#374151}
.markdown-body h4{font-size:14.5px;margin:16px 0 6px}
.markdown-body p{margin:10px 0}
.markdown-body ul,.markdown-body ol{padding-left:24px;margin:10px 0}
.markdown-body li{margin:4px 0}
.markdown-body a{color:var(--accent);text-decoration:none}
.markdown-body a:hover{text-decoration:underline}
.markdown-body code{background:var(--code-bg);padding:2px 6px;border-radius:4px;font-size:12.5px;
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.markdown-body pre{background:#1f2937;color:#e5e7eb;padding:16px 18px;border-radius:9px;overflow-x:auto;margin:14px 0}
.markdown-body pre code{background:transparent;color:inherit;padding:0;font-size:12.5px}
.markdown-body table{border-collapse:collapse;width:100%;margin:14px 0;font-size:13.5px;display:block;overflow-x:auto}
.markdown-body th,.markdown-body td{border:1px solid var(--line);padding:8px 11px;text-align:left;min-width:80px}
.markdown-body th{background:var(--accent-soft);font-weight:600}
.markdown-body tr:nth-child(even){background:#fafbfc}
.markdown-body blockquote{margin:14px 0;padding:10px 16px;background:var(--accent-soft);
  border-left:4px solid var(--accent);color:#374151;border-radius:0 8px 8px 0}
.markdown-body blockquote p{margin:0}
.markdown-body hr{border:none;border-top:1px solid var(--line);margin:24px 0}
.markdown-body strong{font-weight:600}
.footer{text-align:center;color:var(--muted);font-size:12px;padding:30px 20px}
.menu-btn{display:none}
@media(max-width:820px){
  .sidebar{position:fixed;left:-260px;transition:left .2s;z-index:30;box-shadow:2px 0 12px rgba(0,0,0,.1)}
  .sidebar.open{left:0}
  .menu-btn{display:inline-block;background:none;border:1px solid var(--line);border-radius:6px;
    padding:5px 10px;font-size:13px;cursor:pointer}
  .wrap{padding:0 16px} .topbar{padding:12px 16px}
  .markdown-body{padding:18px 16px}
}
</style>
</head>
<body>
<div class="layout">
<aside class="sidebar" id="sidebar">
  <div class="brand">
    <h1>Rice NUE Research Kit</h1>
    <a href="https://github.com/xt-xt135/rice-nue-analysis" target="_blank">github.com/xt-xt135/rice-nue-analysis</a>
    <p>Skill + 文献复现与可靠性验证 · __COUNT__ 篇文档</p>
  </div>
  <div class="nav-title">文档导航</div>
  __NAV__
</aside>
<main class="main">
  <div class="topbar">
    <span class="t">水稻 NUE 数据分析 · 文档站</span>
    <span><button class="menu-btn" onclick="toggleMenu()">目录</button> &nbsp;<span class="s">Skill + Case study</span></span>
  </div>
  <div class="wrap">
    __SECTIONS__
    <div class="footer">Generated from repo Markdown · Rice NUE Research Kit · 2026</div>
  </div>
</main>
</div>
<script>
function setActive(el){
  document.querySelectorAll('.nav-item').forEach(function(n){n.classList.remove('active')});
  el.classList.add('active');
  if(window.innerWidth<=820){document.getElementById('sidebar').classList.remove('open')}
}
function toggleMenu(){document.getElementById('sidebar').classList.toggle('open')}
window.addEventListener('scroll',function(){
  var secs=document.querySelectorAll('.doc'),cur=null;
  secs.forEach(function(s){if(s.getBoundingClientRect().top<=120){cur=s}});
  if(cur){var id=cur.id;document.querySelectorAll('.nav-item').forEach(function(n){
    n.classList.toggle('active',n.getAttribute('href')==='#'+id)})}
});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
