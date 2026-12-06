"""Index TensorTonic solution exports without changing the exported README block."""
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


def metadata(root, slug, files):
    folders = sorted({p.parent for p in files}, key=lambda p: (len(p.parts), p.as_posix()))
    plans = {p.parts[1] for p in folders if p.parts[0] == "study-plans" and len(p.parts) == 3}
    topic = PLAN_TOPICS.get(next(iter(plans)), "Needs metadata") if len(plans) == 1 else "Needs metadata"
    topic, level = SEED.get(slug, (topic, "Unverified"))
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
    for slug, files in solutions.items():
        topic, level = metadata(root, slug, files)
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
        lines.extend(["For a new export without topic or difficulty, add an `index-meta.json` file in its folder. Example: `{\"topic\": \"Linear Algebra\", \"difficulty\": \"Medium\"}`. The next push moves it into the right table.", ""])
    return "\n".join(lines).rstrip()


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
    index = render(root, readme)
    new_readme = wrap_readme(readme, index)
    write(path, new_readme)
    write(root / "SOLUTIONS.md", "# TensorTonic solution index\n\n" + index + "\n")


if __name__ == "__main__":
    main()
