"""Build a self-contained Google Apps Script copy of the Python Journey site."""

from __future__ import annotations

import posixpath
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "apps-script"
SCRIPT_URL = "<?= ScriptApp.getService().getUrl() ?>"
STUDIOS = {
    2: ROOT / "weeks/week-02-variables-types/html/week02-journey.html",
    3: ROOT / "weeks/week-03-conditionals/html/week03-journey.html",
    4: ROOT / "weeks/week-04-strings/html/week04-journey.html",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def build_index() -> None:
    html = read(ROOT / "index.html")
    styles = read(ROOT / "course.css")
    scripts = read(ROOT / "course.js")
    html = html.replace(
        '<link rel="stylesheet" href="course.css">',
        "<?!= include('CourseStyles'); ?>",
    )
    html = html.replace(
        '<script src="course.js" defer></script>',
        "<?!= include('CourseScripts'); ?>",
    )
    html = html.replace("<head>", '<head>\n  <base target="_top">', 1)
    for week in STUDIOS:
        prefix = f"weeks/week-{week:02d}-"
        slug_end = {2: "variables-types", 3: "conditionals", 4: "strings"}[week]
        old = f'{prefix}{slug_end}/html/week{week:02d}-journey.html?v=font-tabs-20261130'
        html = html.replace(old, f"{SCRIPT_URL}?page=week{week:02d}")
        html = html.replace(
            f'href="{old}"',
            f'href="{SCRIPT_URL}?page=week{week:02d}"',
        )
        html = html.replace(
            f'href="{prefix}{slug_end}/html/week{week:02d}-journey.html"',
            f'href="{SCRIPT_URL}?page=week{week:02d}"',
        )
        html = html.replace(f'onload="requestWeekFrameHeight({week})"', "")
    html = html.replace('onload="requestWeek02FrameHeight()"', "")
    html = html.replace(
        'href="weeks/week-15-capstone-project/README.md"',
        'href="https://github.com/CocAgent/python-journey/blob/main/weeks/week-15-capstone-project/README.md" target="_blank" rel="noopener"',
    )

    # The HtmlService iframe and parent have different origins. Size only frames
    # created by this page, using source identity as the trust check.
    bridge = """
<script>
window.addEventListener('message', function(event) {
  if (event.data?.type !== 'python-journey-frame-height') return;
  const frames = [2, 3, 4].map(function(number) {
    return document.getElementById('week' + String(number).padStart(2, '0') + '-journey-frame');
  });
  const frame = frames.find(function(item) { return item && item.contentWindow === event.source; });
  if (frame && Number.isFinite(event.data.height)) {
    frame.style.height = Math.max(900, Math.ceil(event.data.height)) + 'px';
  }
});
</script>
"""
    html = html.replace("</body>", bridge + "</body>")
    scripts = scripts.replace(
        'href="${esc(w.file)}" target="_blank" rel="noopener"',
        'href="${esc(\'https://github.com/CocAgent/python-journey/blob/main/\' + w.file)}" target="_blank" rel="noopener"',
    )
    scripts = scripts.replace(
        'href="${esc(w.file)}"',
        'href="${esc(\'https://github.com/CocAgent/python-journey/blob/main/\' + w.file)}" target="_blank" rel="noopener"',
    )
    (OUTPUT / "Index.html").write_text(html, encoding="utf-8")
    (OUTPUT / "CourseStyles.html").write_text(f"<style>\n{styles}\n</style>", encoding="utf-8")
    (OUTPUT / "CourseScripts.html").write_text(f"<script>\n{scripts}\n</script>", encoding="utf-8")


def build_studios() -> None:
    shared_css = read(ROOT / "weeks/week-studio.css")
    route_by_week = {
        2: f"{SCRIPT_URL}?page=week02",
        3: f"{SCRIPT_URL}?page=week03",
        4: f"{SCRIPT_URL}?page=week04",
    }
    for number, source in STUDIOS.items():
        html = read(source)
        html = html.replace(
            f'../../week-studio.css?v=font-tabs-20261130',
            "data-gas-inline-styles",
        )
        html = html.replace(
            '<link rel="stylesheet" href="data-gas-inline-styles">',
            f"<style>\n{shared_css}\n</style>",
        )
        for target, url in route_by_week.items():
            slug = {2: "week-02-variables-types", 3: "week-03-conditionals", 4: "week-04-strings"}[target]
            html = html.replace(f"../../{slug}/html/week{target:02d}-journey.html", url)
        html = html.replace("../../../index.html#all-weeks", f"{SCRIPT_URL}#all-weeks")
        track_nav = re.search(
            r'<nav\b(?=[^>]*\bclass="(?:studio-track-nav|week02-switcher)")[^>]*>.*?</nav>',
            html,
            flags=re.S,
        )
        if not track_nav:
            raise RuntimeError(f"Could not find week navigation in {source.name}")
        nav_class = "week02-switcher" if number == 2 else "studio-track-nav"
        unified_nav = (
            f'<nav class="{nav_class}" aria-label="Hành trình Python 15 tuần">'
            f'<a href="{SCRIPT_URL}#all-weeks" target="_top" data-all-weeks>'
            '← Hành trình Python · 15 tuần</a></nav>'
        )
        html = html[:track_nav.start()] + unified_nav + html[track_nav.end():]
        html = html.replace(
            "window.parent.postMessage({ type: 'python-journey-show-all-weeks' }, window.location.origin)",
            "window.parent.postMessage({ type: 'python-journey-show-all-weeks' }, '*')",
        )
        slug = {2: "week-02-variables-types", 3: "week-03-conditionals", 4: "week-04-strings"}[number]

        def rewrite_repo_link(match: re.Match[str]) -> str:
            local_path = posixpath.normpath(f"weeks/{slug}/html/{match.group(1)}")
            target_url = f"https://github.com/CocAgent/python-journey/blob/main/{local_path}"
            tag = re.sub(
                r'href="[^"]+"',
                f'href="{target_url}"',
                match.group(0),
                count=1,
            )
            if "target=" not in tag:
                tag = tag[:-1] + ' target="_blank">'
            if "rel=" not in tag:
                tag = tag[:-1] + ' rel="noopener">'
            return tag

        html = re.sub(
            r'<a\b[^>]*href="((?:\.\./|\./)[^"]+)"[^>]*>',
            rewrite_repo_link,
            html,
        )
        if "</body>" in html:
            html = html.replace(
                "</body>",
                """<script>
(function () {
  function report() {
    parent.postMessage({ type: 'python-journey-frame-height', height: document.documentElement.scrollHeight }, '*');
  }
  window.addEventListener('load', report);
  new ResizeObserver(report).observe(document.body);
})();
</script>
</body>""",
            )
        (OUTPUT / f"Week{number:02d}.html").write_text(html, encoding="utf-8")


def main() -> None:
    OUTPUT.mkdir(exist_ok=True)
    build_index()
    build_studios()
    print(f"Apps Script sources generated in {OUTPUT}")


if __name__ == "__main__":
    main()
