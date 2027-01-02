# /// script
# dependencies = ["beautifulsoup4>=4.12,<5"]
# ///
from html import escape
from urllib.parse import urljoin, urlsplit
from subprocess import check_output

from bs4 import BeautifulSoup

from build_projects import INDEX

SOURCE = "https://www.elkrockai.com/research/"


def link(tag):
    url = urljoin(SOURCE, tag["href"])
    if urlsplit(url).scheme != "https":
        raise ValueError(url)
    return f'<a href="{escape(url)}">{escape(tag.get_text(strip=True))}</a>'


def render(page):
    sections = BeautifulSoup(page, "html.parser").select("main section.section")
    if not sections:
        raise ValueError("Missing research sections")
    papers = []
    for section in sections:
        title = link(section.select_one("h2 a"))
        byline = escape(section.select_one("p").get_text(strip=True))
        links = " ".join(map(link, section.select(".actions a")))
        papers.append(f"""
            <article class="paper">
                <div>
                    <h3>{title}</h3>
                    <p>{byline}</p>
                </div>
                <div class="paper-links">{links}</div>
            </article>""")
    return "".join(papers)


if __name__ == "__main__":
    page = check_output(["curl", "-fsSL", "--max-time", "15", SOURCE])
    papers = render(page.decode())
    before, rest = INDEX.read_text(encoding="utf-8").split("<!-- PAPERS:START -->")
    _, after = rest.split("<!-- PAPERS:END -->")
    INDEX.write_text(f"{before}<!-- PAPERS:START -->{papers}\n            <!-- PAPERS:END -->{after}", encoding="utf-8")
