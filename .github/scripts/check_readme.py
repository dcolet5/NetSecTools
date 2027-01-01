#!/usr/bin/env python3
"""Check that README.md still matches netsectools.com (standard library only)."""
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SITE = "https://netsectools.com/"
AUDIT_BADGE = SITE + "api/badge?domain=netsectools.com&type=audit"


def fetch(url):
    """Return (status, final URL, body), retrying temporary failures."""
    request = urllib.request.Request(url, headers={"User-Agent": "readme-check"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                body = response.read().decode("utf-8", "replace")
                return response.status, response.url, body
        except urllib.error.HTTPError as error:
            result = error.code, url, ""
            if error.code != 429 and error.code < 500:
                return result
        except OSError as error:
            result = None, url, str(error)
        if attempt < 2:
            time.sleep(2 * (attempt + 1))
    return result


def find(pattern, text):
    match = re.search(pattern, text)
    return match.group(1) if match else None


def compare(name, in_readme, on_site):
    if in_readme is None or on_site is None:
        where = "README.md" if in_readme is None else "the site"
        return f"{name}: not found in {where}; update the pattern in this script"
    if in_readme != on_site:
        return f"{name}: README.md says {in_readme}, the site says {on_site}"
    print(f"ok    {name}: {in_readme}")
    return None


def main():
    readme_path = Path(sys.argv[1] if len(sys.argv) > 1 else "README.md")
    readme = readme_path.read_text(encoding="utf-8")
    links = set(re.findall(r"\]\((https?://[^)\s]+)\)", readme))
    images = set(re.findall(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", readme))
    urls = sorted(links | {SITE, AUDIT_BADGE})
    with ThreadPoolExecutor(max_workers=4) as pool:
        pages = dict(zip(urls, pool.map(fetch, urls)))

    problems = []
    for url in sorted(links):
        status, final_url, body = pages[url]
        if status != 200:
            problems.append(f"link: {url} returned {status or body}")
        elif final_url.startswith("https://github.com/login?"):
            print(f"ok    link: {url} (asks visitors to sign in)")
        elif final_url.rstrip("/").lower() != url.rstrip("/").lower():
            problems.append(f"link: {url} now redirects to {final_url}")
        else:
            print(f"ok    link: {url}")
    for image in sorted(images):
        if not (readme_path.parent / image).is_file():
            problems.append(f"file: {image} does not exist")

    home = pages[SITE][2]
    badge = pages[AUDIT_BADGE][2]
    problems += filter(None, [
        compare("tools", find(r"There are (\d+) tools", readme),
                find(r"<strong>(\d+)</strong>\s*tools", home)),
        compare("browser tools", find(r"(\d+) tools run entirely in your browser", readme),
                find(r"<strong>(\d+)</strong>\s*run 100% offline", home)),
        compare("screenshot grade", find(r"!\[[^\]]*with grade ([A-F]\+?)", readme),
                find(r"security audit: ([A-F]\+?)", badge)),
    ])
    for problem in problems:
        print(f"FAIL  {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
