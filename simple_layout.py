"""Compact academic portfolio pages, generated from the site's own content."""

from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote
import json

ROOT = Path(__file__).resolve().parent
PROJECTS = json.loads((ROOT / "content/projects.json").read_text(encoding="utf-8"))
EMAIL = "aviralvisheshgoel@iitb.ac.in"
CV_NAME = "Aviral_Vishesh_Goel_CV.pdf"


def e(value):
    return escape(str(value), quote=True)


def favicon():
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="9" fill="#2d6096"/><text x="32" y="44" text-anchor="middle" font-family="Arial,sans-serif" font-size="34" font-weight="700" fill="white">A</text></svg>'
    return "data:image/svg+xml," + quote(svg)


def header(active):
    links = [("Research", "/research/", "research"), ("Blog", "/blog/", "blog"), ("CV", "/cv/", "cv")]
    navigation = "".join(
        f'<a href="{url}"{(" aria-current=" + chr(34) + "page" + chr(34)) if key == active else ""}>{label}</a>'
        for label, url, key in links
    )
    return f'''<header class="profile"><div class="avatar"><img src="/assets/aviral-portrait.webp" alt="Aviral Vishesh Goel" width="118" height="118" decoding="async"></div>
      <div class="profile-text"><h1><a href="/">Aviral Vishesh Goel</a></h1>
      <p>Electrical Engineering · IIT Bombay</p>
      <nav aria-label="Site navigation"><a href="mailto:{EMAIL}">{EMAIL}</a>{navigation}</nav></div></header>'''


def section_title(title, ident=None):
    return f'<h2 class="section-title"{f" id={chr(34)}{ident}{chr(34)}" if ident else ""}>{e(title)}</h2>'


def page(title, description, active, body):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <meta name="theme-color" content="#ffffff"><meta name="description" content="{e(description)}">
      <title>{e(title)} · Aviral Vishesh Goel</title>
      <link rel="icon" type="image/svg+xml" href="{favicon()}">
      <link rel="stylesheet" href="/assets/style.css"></head><body>
      <div class="site-wrap">{header(active)}<main id="main">{body}</main>
      <footer>Aviral Vishesh Goel · <a href="mailto:{EMAIL}">{EMAIL}</a></footer></div>
      </body></html>'''


def news_row(when, description):
    return f'<div class="news-row"><time>{e(when)}</time><p>{description}</p></div>'


def project_card(project):
    paragraphs = "".join(f'<p>{e(paragraph)}</p>' for paragraph in project["paragraphs"])
    return f'''<article class="project-item"><div class="project-heading"><h4>{e(project['title'])}</h4>
      <span>{e(project['eyebrow'].split('·')[-1].strip())}</span></div>
      <p class="project-context">{e(project['collaborators'])}</p>
      <p>{e(project['summary'])}</p>
      <details><summary>Details</summary><div class="project-details">{paragraphs}</div></details>
      <a class="project-page" href="/research/{e(project['slug'])}/">Project page</a></article>'''


def home():
    bio = f'''<p class="bio">I am a dual-degree(B.Tech + M.Tech) student in Electrical Engineering at <strong>IIT Bombay</strong>, with minors in Computer Science and AI & Data Science. My research with
<a href="https://sites.google.com/view/sharayu-homepage/home"><strong>Prof. Sharayu Moharir</strong></a>
and
<a href="https://sites.google.com/view/pranay-sharma"><strong>Prof. Pranay Sharma</strong></a>
focuses on federated and online learning under delayed feedback. I am interested in when multiple clients improve learning despite communication delays and heterogeneous data. Previously, I worked on chip performance at <strong>Qualcomm</strong> and optical neuromorphic hardware at <strong>TU Braunschweig</strong>.</p>'''
    news = "".join([
        news_row("Summer 2026", "Returned to <strong>Qualcomm</strong> for post-silicon performance analysis, matrix acceleration, and sparse ARMv9 SME workloads."),
        news_row("2025–present", "Researching <strong>federated online learning with delays</strong> with Prof. Sharayu Moharir and Prof. Pranay Sharma at IIT Bombay."),
        news_row("Jun 2025", "Won first place at Qualcomm’s <strong>HaQathon</strong> for an on-device driver emotion and drowsiness detection system."),
        news_row("Summer 2025", "Interned at <strong>Qualcomm</strong> on CPUSS performance and power, benchmarking ARM SoCs"),
        news_row("Summer 2024", "Selected for a research intern at <strong>TU Braunschweig</strong>(Germany), developing a faster communication interface for optical neuromorphic computing."),
    ])
    learning = "".join(project_card(project) for project in PROJECTS[:2])
    systems = project_card(PROJECTS[2])
    body = f'''{bio}
      <section>{section_title('News')}<div class="news-list">{news}</div></section>
      <section>{section_title('Research Projects', 'research-projects')}
        <p class="section-links"><a href="#learning">Learning & optimization</a><a href="#hardware">Hardware systems</a></p>
        <h3 id="learning">Learning & optimization</h3>{learning}
        <h3 id="hardware">Hardware systems</h3>{systems}</section>
      <section>{section_title('Industry Experience')}
        <div class="experience-item"><div class="entry-heading"><h3>Qualcomm</h3><span>Summers 2025 & 2026</span></div>
        <p class="entry-subtitle">Interim Engineering Intern · CPUSS performance and power</p>
        <p>Benchmarked ARM SoCs and a custom matrix accelerator, studied sparse computation on ARMv9 SME, and automated performance characterization. Earlier work included post-silicon validation, power analysis, and benchmark reporting.</p></div></section>
      <section>{section_title('Teaching (Teaching Assistant)')}
        <div class="plain-row"><strong>EE601 · Statistical Signal Processing</strong><span>Fall 2026</span></div>
        <div class="plain-row"><strong>EE229 · Signal Processing</strong><span>Fall 2025</span></div>
        <div class="plain-row"><strong>MA105 · Calculus</strong><span>Fall 2023</span></div></section>
      <section>{section_title('Skills')}
        <p class="skill-line"><strong>Programming:</strong> Python, C/C++, MATLAB, Verilog, VHDL</p>
        <p class="skill-line"><strong>Machine learning:</strong> PyTorch, TensorFlow, scikit-learn, NumPy, Pandas</p>
        <p class="skill-line"><strong>Systems:</strong> ARM performance analysis, embedded development, FPGA design</p></section>
      <section>{section_title('Education')}
        <div class="entry-heading"><h3>Indian Institute of Technology Bombay</h3><span>Expected May 2027</span></div>
        <p>B.Tech + M.Tech in Electrical Engineering</p>
        <p>Dual minors in Computer Science and AI & Data Science.</p>
        <p>Grade: 9.07/10</p></section>
      <section>{section_title('Writing')}<p>I plan to share research notes and essays on the <a href="/blog/">blog</a>.</p></section>'''
    return page("Home", "Aviral Vishesh Goel — research, projects, experience, writing, and CV.", "home", body)


def research_index():
    cards = "".join(project_card(project) for project in PROJECTS)
    body = f'''<section>{section_title('Research Projects')}<p>My work spans online learning, federated learning, and hardware systems.</p>{cards}</section>'''
    return page("Research", "Research projects by Aviral Vishesh Goel.", "research", body)


def research_detail(project):
    paragraphs = "".join(f'<p>{e(paragraph)}</p>' for paragraph in project["paragraphs"])
    tags = ", ".join(e(tag) for tag in project["tags"])
    body = f'''<article class="detail-page"><p><a href="/research/">Research projects</a></p>
      {section_title(project['title'])}<p class="entry-subtitle">{e(project['eyebrow'])}</p>
      <p class="detail-summary">{e(project['summary'])}</p>{paragraphs}
      <p><strong>Context:</strong> {e(project['collaborators'])}</p>
      <p><strong>Areas:</strong> {tags}</p></article>'''
    return page(project["title"], project["summary"], "research", body)


def blog_index(posts):
    if posts:
        entries = "".join(f'''<article class="post-item"><div class="entry-heading"><h3><a href="/blog/{e(post['slug'])}/">{e(post['title'])}</a></h3><span>{e(post['date'])}</span></div><p>{e(post['summary'])}</p></article>''' for post in posts)
    else:
        entries = '<p>No posts yet. I’ll share research notes and ideas here as they take shape.</p>'
    body = f'<section>{section_title("Blog")}{entries}</section>'
    return page("Blog", "Writing about learning, optimization, and computer systems.", "blog", body)


def blog_detail(post):
    body = f'''<article class="detail-page"><p><a href="/blog/">Blog</a></p>{section_title(post['title'])}
      <p class="entry-subtitle">{e(post['date'])}</p><p class="detail-summary">{e(post['summary'])}</p>
      <div class="prose">{post['body']}</div></article>'''
    return page(post["title"], post["summary"], "blog", body)


def cv_page():
    body = f'''<section>{section_title('CV')}<p>My education, research, projects, teaching, and experience are in the PDF below.</p>
      <p><a href="/assets/{CV_NAME}" download>Download CV (PDF)</a></p>
      <iframe class="cv-frame" src="/assets/{CV_NAME}#view=FitH" title="Aviral Vishesh Goel CV PDF"></iframe>
      <p class="cv-fallback">If the preview is unavailable, <a href="/assets/{CV_NAME}">open the PDF</a>.</p></section>'''
    return page("CV", "Curriculum vitae of Aviral Vishesh Goel.", "cv", body)
