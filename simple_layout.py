"""A compact, single-page academic portfolio."""

from html import escape
from pathlib import Path
from urllib.parse import quote
import json

ROOT = Path(__file__).resolve().parent
PROJECTS = json.loads((ROOT / "content/projects.json").read_text(encoding="utf-8"))
EMAIL = "aviralvisheshgoel@iitb.ac.in"
CV_NAME = "Aviral_Vishesh_Goel_CV.pdf"

MATERIALS = [
    ("Lecture 04", "Lecture notes · PDF", "lecture-04.pdf"),
    ("Online Mirror Descent", "Presentation · PDF", "omd-presentation.pdf"),
    ("DS605 Autumn scribes", "Course notes · PDF", "ds605-autumn-scribes.pdf"),
    ("DS605 lecture 14", "Scribe notes · PDF", "ds605-lecture-14.pdf"),
    ("DS608 lecture 7", "Source files · ZIP", "ds608-lecture-7.zip"),
]


def e(value):
    return escape(str(value), quote=True)


def favicon():
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="9" fill="#2d6096"/><text x="32" y="44" text-anchor="middle" font-family="Arial,sans-serif" font-size="34" font-weight="700" fill="white">A</text></svg>'
    return "data:image/svg+xml," + quote(svg)


def header():
    links = [
        ("Home", "#top"),
        ("Research", "#research"),
        ("Notes", "#notes"),
        ("CV", "#cv"),
    ]
    navigation = "".join(f'<a href="{url}">{label}</a>' for label, url in links)
    return f'''<header class="profile"><div class="avatar"><img src="/assets/aviral-portrait.webp" alt="Aviral Vishesh Goel" width="118" height="118" decoding="async"></div>
      <div class="profile-text"><h1>Aviral Vishesh Goel</h1>
      <p>Electrical Engineering · IIT Bombay</p>
      <nav aria-label="Site navigation">{navigation}<a href="mailto:{EMAIL}">Email</a></nav></div></header>'''


def section_title(title, ident):
    return f'<h2 class="section-title" id="{ident}">{e(title)}</h2>'


def page(body):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <meta name="theme-color" content="#ffffff">
      <meta name="description" content="Aviral Vishesh Goel — research, notes, experience, and CV.">
      <title>Aviral Vishesh Goel</title>
      <link rel="icon" type="image/svg+xml" href="{favicon()}">
      <link rel="stylesheet" href="/assets/style.css">
      <script defer src="/assets/traffic.js"></script></head><body>
      <div class="site-wrap" id="top">{header()}<main id="main">{body}</main>
      <footer>Aviral Vishesh Goel · <a href="mailto:{EMAIL}">{EMAIL}</a></footer></div>
      </body></html>'''


def news_row(when, description):
    return f'<div class="news-row"><time>{e(when)}</time><p>{description}</p></div>'


def project_card(project):
    paragraphs = "".join(f'<p>{e(paragraph)}</p>' for paragraph in project["paragraphs"])
    report = project.get("report")
    link = ""
    if report:
        link = (f' <a href="/assets/reports/{quote(report["file"])}" target="_blank" '
                f'rel="noopener noreferrer">{e(report["label"])} (PDF)</a>')
    return f'''<article class="project-item"><div class="project-heading"><h4>{e(project['title'])}</h4>
      <span>{e(project['eyebrow'].split('·')[-1].strip())}</span></div>
      <p class="project-context">{e(project['collaborators'])}</p>
      <p>{e(project['summary'])}{link}</p>
      <details><summary>Details</summary><div class="project-details">{paragraphs}</div></details></article>'''


def blog_post(post):
    return f'''<article class="post-item"><div class="entry-heading"><h3>{e(post['title'])}</h3>
      <span>{e(post['date'])}</span></div><p>{e(post['summary'])}</p>
      <details><summary>Read post</summary><div class="prose">{post['body']}</div></details></article>'''


def material_item(title, description, filename):
    return f'''<li class="material-item"><div><a href="/assets/notes/{e(filename)}" target="_blank" rel="noopener noreferrer">{e(title)}</a>
      <p>{e(description)}</p></div></li>'''


def home(posts):
    bio = '''<p class="bio">I am a dual-degree student(B.Tech + M.Tech) in Electrical Engineering at <strong>IIT Bombay</strong>, with minors in Computer Science and AI & Data Science. My research with <a href="https://sites.google.com/view/sharayu-homepage/home">Prof. Sharayu Moharir</a> and <a href="https://sites.google.com/view/pranay-sharma">Prof. Pranay Sharma</a> focuses on federated and online learning under delayed feedback. I am interested in when multiple clients improve learning despite communication delays and heterogeneous data. Previously, I worked on chip performance at <strong>Qualcomm</strong> and optical neuromorphic hardware at <strong>TU Braunschweig</strong>.</p>'''
    news = "".join([
        news_row("Summer 2026", "Returned to <strong>Qualcomm</strong> for post-silicon performance analysis, matrix acceleration, and sparse ARMv9 SME workloads."),
        news_row("2025–present", "Researching <strong>federated online learning with delays</strong> with Prof. Sharayu Moharir and Prof. Pranay Sharma at IIT Bombay."),
        news_row("Jun 2025", "Won first place at Qualcomm’s <strong>HaQathon</strong> for an on-device driver emotion and drowsiness detection system."),
        news_row("Summer 2024", "Research intern at <strong>TU Braunschweig</strong>, developing a faster communication interface for optical neuromorphic computing."),
    ])
    learning = "".join(project_card(project) for project in PROJECTS[:2])
    systems = "".join(project_card(project) for project in PROJECTS[2:])
    materials = "".join(material_item(*item) for item in MATERIALS)
    body = f'''{bio}
      <section>{section_title('News', 'news')}<div class="news-list">{news}</div></section>
      <section>{section_title('Research', 'research')}
        <h3>Learning & optimization</h3>{learning}
        <h3>Hardware systems</h3>{systems}</section>
      <section>{section_title('Experience', 'experience')}
        <div class="experience-item"><div class="entry-heading"><h3>Qualcomm</h3><span>Summers 2025 & 2026</span></div>
        <p class="entry-subtitle">Interim Engineering Intern · CPUSS performance and power</p>
        <p>Benchmarked ARM SoCs and a custom matrix accelerator, studied sparse computation on ARMv9 SME, and automated performance characterization.</p></div></section>
      <section>{section_title('Teaching', 'teaching')}
        <div class="plain-row"><strong>EE601 · Statistical Signal Processing</strong><span>Fall 2026</span></div>
        <div class="plain-row"><strong>EE229 · Signal Processing</strong><span>Fall 2025</span></div>
        <div class="plain-row"><strong>MA105 · Calculus</strong><span>Fall 2023</span></div></section>
      
      <section>{section_title('Notes & Presentations', 'notes')}
        <ul class="material-list">{materials}</ul></section>
      <section>{section_title('Education', 'education')}
        <div class="entry-heading"><h3>Indian Institute of Technology Bombay</h3><span>Expected May 2027</span></div>
        <p>B.Tech + M.Tech in Electrical Engineering <br> 
        Dual minors in Computer Science and AI & Data Science <br> 
        Grade: 9.07/10</p></section>
      <section>{section_title('CV', 'cv')}
        <p>Education, research, projects, teaching, and experience.</p>
        <p><a href="/assets/{CV_NAME}" target="_blank" rel="noopener noreferrer">View CV (PDF)</a> · <a href="/assets/{CV_NAME}" download>Download CV</a></p></section>'''
    return page(body)
