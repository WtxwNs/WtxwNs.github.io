from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile, copytree, rmtree
from xml.etree import ElementTree as ET

import frontmatter
import markdown
from jinja2 import Environment, FileSystemLoader, StrictUndefined


ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
BASE = "https://wtxwns.github.io"
SHOW_HOME_WRITING = False
templates = Environment(loader=FileSystemLoader(ROOT / "templates"),
                        autoescape=True, undefined=StrictUndefined)


def section(filename):
    return markdown.markdown((CONTENT / filename).read_text(encoding="utf-8"))


def write_page(folder, route, template, **values):
    target = folder / route / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(templates.get_template(template).render(show_home_writing=SHOW_HOME_WRITING, **values), encoding="utf-8")


def build(folder):
    posts = {"zh": [], "en": []}
    for path in sorted((CONTENT / "articles").glob("*.md")):
        article = frontmatter.load(str(path))
        if article.get("draft", False):
            continue
        lang = article["lang"]
        route = f"{lang}/blog/{path.stem}"
        post = dict(title=article["title"], date=article["date"].isoformat(),
                    url=f"/{route}/", body=markdown.markdown(article.content))
        posts[lang].append(post)
        write_page(folder, route, "article.html", lang=lang, post=post)

    for lang, articles in posts.items():
        articles.sort(key=lambda item: item["date"], reverse=True)
        write_page(folder, f"{lang}/blog", "blog.html", lang=lang, posts=articles)
        profile = frontmatter.load(str(CONTENT / f"{lang}.md"))
        write_page(folder, lang, "home.html", lang=lang, posts=articles,
                   profile=profile.metadata, intro=markdown.markdown(profile.content),
                   contacts=section("contact.md"), background=section(f"background.{lang}.md"),
                   papers=section("papers.md"),
                   projects=section(f"projects.{lang}.md"))
        for route, anchor in {"about": "profile", "academic": "profile", "cv": "background",
                              "links": "contact", "publications": "papers",
                              "projects": "projects"}.items():
            write_page(folder, f"{lang}/{route}", "redirect.html", lang=lang,
                       destination=f"/{lang}/#{anchor}")
    write_page(folder, "", "redirect.html", lang="en", destination="/en/")
    copyfile(ROOT / "style.css", folder / "style.css")
    copytree(ROOT / "fonts", folder / "fonts")
    copyfile(ROOT / "favicon.svg", folder / "favicon.svg")
    copyfile(CONTENT / "portrait.jpg", folder / "portrait.jpg")

    channel = ET.Element("channel")
    for key, value in dict(title="Tongxi Wang", description="Research notes", link=BASE).items():
        ET.SubElement(channel, key).text = value
    for post in sorted(posts["zh"] + posts["en"], key=lambda p: p["date"], reverse=True):
        item = ET.SubElement(channel, "item")
        for key, value in dict(title=post["title"], link=BASE + post["url"],
                               guid=BASE + post["url"]).items():
            ET.SubElement(item, key).text = value
    rss = ET.Element("rss", version="2.0")
    rss.append(channel)
    ET.ElementTree(rss).write(folder / "rss.xml", encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    work = ROOT / ".work"
    work.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=work) as staging:
        output = Path(staging) / "site"
        build(output)
        destination = ROOT / "_site"
        if destination.exists():
            rmtree(destination)
        output.rename(destination)
