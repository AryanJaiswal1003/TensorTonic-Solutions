"""Index TensorTonic solution exports without changing the exported README block."""
from concurrent.futures import ThreadPoolExecutor
import html
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import quote, urlsplit

BADGE = '<p align="center">\n  <img src="https://www.tensortonic.com/api/badge/aryanjaiswal1003.svg" alt="TensorTonic Verified Solutions" width="100%" />\n</p>'
NATIVE_START = "<!-- tensortonic:start -->"
NATIVE_END = "<!-- tensortonic:end -->"
START = "<!-- solution-index:start -->"
END = "<!-- solution-index:end -->"
OPEN = "<!-- solution-index:export-open -->\n<details>\n<summary>TensorTonic's original sync table and badge</summary>\n\n"
CLOSE = "\n\n</details>\n<!-- solution-index:export-close -->"
ORDER = ["Linear Algebra", "Probability & Statistics", "Data Preprocessing & Feature Engineering", "Optimization", "Classical ML", "Metrics & Evaluation", "Neural Networks", "Sequence Models", "NLP & LLMs", "Computer Vision", "Inference", "Reinforcement Learning"]
LEVELS = ["Easy", "Medium", "Hard", "Unverified"]
# Hand-curated for existing solutions. Category is the primary study topic.
SEED = {}
for topic, groups in [
    (ORDER[0], [
        "dot-product cosine-similarity matrix-transpose euclidean-distance",
        "matrix-normalization eigenvalues matrix-inverse",
        "pca-projection",
    ]),
    (ORDER[1], [
        "mean-median-mode sample-var-std expected-value-discrete bernoulli-pmf binomial-pmf-cdf covariance-matrix",
        "pearson-correlation poisson-pmf-cdf t-test-one-sample bootstrap-mean",
        "",
    ]),
    (ORDER[2], ["target-encoding zscore-standardization", "one-hot-encoding", ""]),
]:
    for difficulty, slugs in zip(LEVELS, groups):
        for slug in slugs.split():
            SEED[slug] = (topic, difficulty)

# Public Linear Algebra plan's labels; no problem text or credentials needed:
# https://www.tensortonic.com/study-plans/math-linear-algebra
for level, slugs in zip(LEVELS, (
    """la-cosine-similarity la-dot-product la-euclidean-distance la-hadamard-product
    la-linear-combination la-matrix-determinant la-matrix-multiply la-matrix-rank
    la-matrix-trace la-matrix-transpose la-matrix-vector-multiply la-orthogonal-projection
    la-outer-product la-solve-linear-system la-svd-components la-vector-norms la-vector-projection""",
    """la-eigendecomposition la-gram-schmidt la-least-squares la-low-rank-approx
    la-lu-decomposition la-mahalanobis la-pca-from-scratch""",
    """la-cholesky la-pseudoinverse la-qr-decomposition la-rbf-kernel la-scaled-attention la-whitening""",
)):
    for slug in slugs.split():
        SEED[slug] = ("Linear Algebra", level)

PLAN_TOPICS = {"math-linear-algebra": "Linear Algebra"}

SLUG = re.compile(r"[a-z0-9][a-z0-9_-]*\Z")
CODE = {".py": "Python", ".ipynb": "Notebook", ".sql": "SQL", ".cpp": "C++", ".cu": "CUDA", ".c": "C", ".rs": "Rust", ".js": "JavaScript", ".ts": "TypeScript"}
URL = re.compile(r"https://(?:www\.)?tensortonic\.com/[A-Za-z0-9_/%.-]+")


def cell(text):
    escaped = html.escape(" ".join(str(text).split()), quote=False)
    return re.sub(r"([|\[\]`*\\])", lambda m: f"&#{ord(m[0])};", escaped)


def tracked_paths(root):
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode("utf-8", errors="surrogateescape")
    return {PurePosixPath(path) for path in paths.split("\0") if path}


def tracked(root, paths):
    found = {}
    for p in paths:
        if p.suffix not in CODE:
            continue
        if len(p.parts) != 2 and not (
            len(p.parts) == 4 and p.parts[0] == "study-plans" and SLUG.fullmatch(p.parts[1])
        ):
            continue
        slug = p.parent.name
        if not SLUG.fullmatch(slug) or p.stem not in {slug, "solution"}:
            continue
        path = root / p
        if path.is_file() and not path.is_symlink() and not any(
            (root / folder).is_symlink() for folder in p.parents
        ):
            found.setdefault(slug, set()).add(p)
    return found


def native_rows(readme):
    if NATIVE_START not in readme or NATIVE_END not in readme:
        return {}
    block = readme.partition(NATIVE_START)[2].partition(NATIVE_END)[0]
    data = {}
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        matches = URL.findall(line)
        if not matches:
            continue
        url = matches[-1].rstrip(".")
        path = urlsplit(url).path.rstrip("/")
        if not path.startswith("/problems/"):
            continue
        slug = path.rsplit("/", 1)[-1]
        if SLUG.fullmatch(slug):
            data[slug] = (html.unescape(line.split("|", 2)[1].strip()), url)
    return data


SOURCE = "https://www.tensortonic.com"
LABELS = tuple(LEVELS[:3])
LINK = re.compile(r'<link\b[^>]*\brel="canonical"[^>]*\bhref="([^"]+)"', re.I)
HEADING = re.compile(r'<h1\b[^>]*>(.*?)</h1>', re.S | re.I)
TAG = re.compile(r'<span\b[^>]*class="[^"]*\bmin-w-0 break-words\b[^"]*"[^>]*>([^<]+)</span>', re.S)
DIFFICULTY = re.compile(r'<span\b[^>]*class="[^"]*\bwhitespace-nowrap\b[^"]*"[^>]*>\s*(Easy|Medium|Hard)\s*</span>', re.S)
CACHE_MARKER = re.compile(r'^<!-- tensortonic-public-metadata: (.+) -->$', re.M)
TOPIC_LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9 /&+.,()_-]{0,79}\Z")
TOPIC_ALIASES = {
    "Probability and Statistics": "Probability & Statistics",
    "Data Processing": "Data Preprocessing & Feature Engineering",
    "Feature Engineering": "Data Preprocessing & Feature Engineering",
    "Classic ML": "Classical ML",
    "NLP": "NLP & LLMs",
    "Transformers": "NLP & LLMs",
    "Activation Functions": "Neural Networks",
}
MAX_PAGE_BYTES = 2_000_000
MAX_LOOKUPS = 32
# Verified on the public problem page; do not regress if the first CI fetch is down.
BOOTSTRAP = {"manhattan-distance": ("Linear Algebra", "Easy")}


def download_public(path):
    # HTTPS only, never follow a redirect, never send credentials.
    result = subprocess.run(
        ["curl", "--disable", "--fail", "--silent", "--show-error", "--proto", "=https",
         "--connect-timeout", "10", "--max-time", "15", "--max-filesize", str(MAX_PAGE_BYTES),
         "--header", "Accept: text/html", SOURCE + path],
        capture_output=True, timeout=17,
    )
    return result.stdout.decode("utf-8", errors="replace") if result.returncode == 0 else ""


def parse_public_problem(page, slug, preferred_topic):
    # Only badges visibly rendered beside this problem's H1 are eligible.
    # Related problems and embedded JavaScript data are not metadata sources.
    canonical = LINK.search(page)
    heading = HEADING.search(page)
    if not canonical or urlsplit(html.unescape(canonical[1])).path != f"/problems/{slug}" or not heading:
        return None
    header = page[heading.end():heading.end() + 10000].split('<div class="border-b border-border"', 1)[0]
    if '<script' in header:
        header = header.split('<script', 1)[0]
    levels = set(DIFFICULTY.findall(header))
    labels = [html.unescape(tag).strip() for tag in TAG.findall(header)]
    tags = [TOPIC_ALIASES.get(tag, tag) for tag in labels if TOPIC_LABEL.fullmatch(tag)]
    if len(levels) != 1 or not tags:
        return None
    topic = preferred_topic if preferred_topic in tags else tags[0]
    return topic, levels.pop()


def read_cache(root):
    previous = root / "SOLUTIONS.md"
    if not previous.is_file() or previous.is_symlink():
        return {}
    match = CACHE_MARKER.search(previous.read_text(encoding="utf-8"))
    if not match:
        return {}
    try:
        data = json.loads(match[1])
    except ValueError:
        return {}
    if not isinstance(data, dict):
        return {}
    return {
        slug: tuple(values)
        for slug, values in data.items()
        if SLUG.fullmatch(slug) and isinstance(values, list) and len(values) == 2
        and isinstance(values[0], str) and TOPIC_LABEL.fullmatch(values[0])
        and "--" not in values[0] and values[1] in LABELS
    }


def public_metadata(slug, preferred_topic, plans):
    try:
        page = download_public("/problems/" + slug)
        result = parse_public_problem(page, slug, preferred_topic)
        if result and "--" not in result[0]:
            return result
    except (OSError, ValueError, subprocess.TimeoutExpired):
        pass
    # A paywalled exercise may still have public metadata on its study plan.
    for plan in sorted(plans)[:2]:
        try:
            page = download_public("/study-plans/" + plan)
            heading = HEADING.search(page)
            if not heading:
                continue
            card = re.search(r'<a\b[^>]+\bhref="/problems/' + re.escape(slug) + r'(?:\?[^"]*)?"[^>]*>(.*?)</a>', page, re.S)
            if not card:
                continue
            badges = re.findall(r'>\s*(Easy|Medium|Hard)\s*</(?:span|div)>', card[1])
            topic = PLAN_TOPICS.get(plan) or html.unescape(re.sub(r"<[^>]+>", "", heading[1])).strip()
            if len(set(badges)) == 1 and TOPIC_LABEL.fullmatch(topic) and "--" not in topic:
                return topic, badges[0]
        except (OSError, ValueError, subprocess.TimeoutExpired):
            continue
    print(f"Could not verify public TensorTonic metadata for {slug}.")
    return None


def plan_ids(files):
    return {p.parts[1] for p in files if len(p.parts) == 4 and p.parts[0] == "study-plans"}


def refresh_public(root, solutions, exports):
    cache = {slug: item for slug, item in read_cache(root).items() if slug in solutions}
    jobs = []
    for slug, files in sorted(solutions.items()):
        if slug in cache or slug in SEED or (slug not in exports and not plan_ids(files)):
            continue
        topic, level = metadata(root, slug, files, {})
        if topic != "Needs metadata" and level in LABELS:
            continue
        jobs.append((slug, topic, plan_ids(files)))
    if len(jobs) > MAX_LOOKUPS:
        print(f"Deferring {len(jobs) - MAX_LOOKUPS} metadata lookups to a future run.")
    with ThreadPoolExecutor(max_workers=8) as pool:
        work = [(slug, pool.submit(public_metadata, slug, topic, plans)) for slug, topic, plans in jobs[:MAX_LOOKUPS]]
        for slug, future in work:
            item = future.result() or BOOTSTRAP.get(slug)
            if item:
                cache[slug] = item
    return cache


def metadata(root, slug, files, public):
    folders = sorted({p.parent for p in files}, key=lambda p: (len(p.parts), p.as_posix()))
    plans = plan_ids(files)
    topic = PLAN_TOPICS.get(next(iter(plans)), "Needs metadata") if len(plans) == 1 else "Needs metadata"
    topic, level = public.get(slug, SEED.get(slug, (topic, "Unverified")))
    for folder in folders:
        override = root / folder / "index-meta.json"
        if not override.is_file() or override.is_symlink():
            continue
        try:
            data = json.loads(override.read_text(encoding="utf-8"))
            new_topic, new_level = data.get("topic", topic), data.get("difficulty", level)
            if not isinstance(new_topic, str) or not 1 <= len(new_topic.strip()) <= 100 or new_level not in LEVELS:
                raise ValueError("use a topic and difficulty Easy, Medium, or Hard")
            return new_topic.strip(), new_level
        except (OSError, ValueError, AttributeError) as exc:
            print(f"Warning: ignoring invalid {folder}/index-meta.json: {exc}")
    return topic, level


def render(root, readme):
    exports = native_rows(readme)
    groups = {}
    paths = tracked_paths(root)
    solutions = tracked(root, paths)
    missing = sorted(exports.keys() - solutions.keys())
    if missing:
        raise ValueError("TensorTonic lists solutions with no recognized tracked code: " + ", ".join(missing))
    public = refresh_public(root, solutions, exports)
    for slug, files in solutions.items():
        topic, level = metadata(root, slug, files, public)
        title, link = exports.get(slug, (slug.replace("-", " ").replace("_", " ").title(), ""))
        links = " · ".join(f"[{CODE[p.suffix]}](./{quote(p.as_posix())})" for p in sorted(files))
        problem = f"[{cell(title)}]({link})" if link else cell(title)
        notes = {
            candidate
            for code in files
            for candidate in (code.with_suffix(".notes.md"), code.with_name(f"{slug}.notes.md"))
            if candidate in paths and (root / candidate).is_file() and not (root / candidate).is_symlink()
        }
        note_links = " · ".join(f"[Notes](./{quote(p.as_posix())})" for p in sorted(notes)) or "—"
        groups.setdefault(topic, []).append((LEVELS.index(level), title.casefold(), slug, problem, links, note_links))

    lines = ["## Solutions by topic", "", f"**{sum(map(len, groups.values()))} solutions** · Easy → Medium → Hard within each topic.", ""]
    for topic in sorted(groups, key=lambda t: (t == "Needs metadata", ORDER.index(t) if t in ORDER else len(ORDER), t.casefold(), t)):
        rows = groups[topic]
        lines.extend([f"### {cell(topic)} ({len(rows)})", "", "| Problem | Difficulty | Code | Notes |", "| --- | --- | --- | --- |"])
        for rank, _, _, problem, links, note_links in sorted(rows):
            lines.append(f"| {problem} | {LEVELS[rank]} | {links} | {note_links} |")
        lines.append("")
    if any(rank == LEVELS.index("Unverified") for rows in groups.values() for rank, *_ in rows) or "Needs metadata" in groups:
        lines.extend(["If TensorTonic does not publish readable metadata for an export, add an `index-meta.json` file in its folder. Example: `{\"topic\": \"Linear Algebra\", \"difficulty\": \"Medium\"}`. The next push moves it into the right table.", ""])
    return "\n".join(lines).rstrip(), public


def wrap_readme(readme, index):
    if START in readme or END in readme:
        if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
            raise ValueError("README index markers are invalid; refusing to overwrite README")
        readme = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n{0,2}", "", readme, count=1, flags=re.S)
    readme = readme.replace(OPEN, "", 1).replace(CLOSE, "", 1)
    block = f"{START}\n{BADGE}\n\n{index}\n\n[Open the standalone solution index](SOLUTIONS.md).\n{END}"
    if NATIVE_START not in readme and NATIVE_END not in readme:
        return readme.rstrip() + "\n\n" + block + "\n"
    if readme.count(NATIVE_START) != 1 or readme.count(NATIVE_END) != 1 or readme.index(NATIVE_START) > readme.index(NATIVE_END):
        raise ValueError("TensorTonic sync markers are invalid; refusing to overwrite README")
    before, rest = readme.split(NATIVE_START)
    native, after = rest.split(NATIVE_END)
    # The upstream sync can restore its copy of the badge. Render only one
    # copy, above the foldout, and leave the exported table unchanged.
    native = re.sub(r'<p align="center">\s*<img src="https://www\.tensortonic\.com/api/badge/aryanjaiswal1003\.svg"[^>]*>\s*</p>\r?\n', "", native, count=1)
    return before.rstrip() + "\n\n" + block + "\n\n" + OPEN + NATIVE_START + native + NATIVE_END + CLOSE + after


def write(path, content):
    if path.is_symlink():
        raise ValueError(f"Refusing to write symlink: {path.name}")
    if not path.exists() or path.read_bytes() != content.encode("utf-8"):
        path.write_bytes(content.encode("utf-8"))
        print(f"Updated {path.name}")


def main():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    path = root / "README.md"
    readme = path.read_bytes().decode("utf-8") if path.exists() else "# TensorTonic Solutions\n"
    index, public = render(root, readme)
    new_readme = wrap_readme(readme, index)
    write(path, new_readme)
    cache = json.dumps(public, sort_keys=True, ensure_ascii=True)
    write(root / "SOLUTIONS.md", "# TensorTonic solution index\n\n" + index
          + f"\n\n<!-- tensortonic-public-metadata: {cache} -->\n")


if __name__ == "__main__":
    main()
