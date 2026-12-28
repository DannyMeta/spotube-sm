"""Applies the SM changes to a copy of Spotube's source code.
Run: python apply_changes.py <spotube source folder> <owner/repo of this GitHub page>
Every edit must match exactly once. If Spotube's code changed too much, this stops and nothing is written.
"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KT = "composeApp/src/commonMain/kotlin/org/spotube/spotube/"

LOGO = """androidx.compose.foundation.Image(
                        imageVector = org.spotube.spotube.resources.SmLogo,
                        contentDescription = "SM",
                        colorFilter = androidx.compose.ui.graphics.ColorFilter.tint(AppTheme.colors.onSurface)
                    )"""


def calls(text, name):
    """(start, end) of every call such as Text( ... ) whose name matches, up to its own closing bracket."""
    for match in re.finditer(r"(?<![\w.])(?:" + name + r")\(", text):
        depth, quoted, i = 0, False, match.end() - 1
        while i < len(text):
            c = text[i]
            if quoted:
                if c == "\\":
                    i += 1
                elif c == '"':
                    quoted = False
            elif c == '"':
                quoted = True
            elif c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    yield match.start(), i + 1
                    break
            i += 1


def replace_call(name, needs, new):
    """Replaces the one call with this name that contains all the given patterns."""
    def edit(text):
        found = [(a, b) for a, b in calls(text, name) if all(re.search(n, text[a:b]) for n in needs)]
        if len(found) == 1:
            a, b = found[0]
            text = text[:a] + new + text[b:]
        return text, len(found)
    return edit


def replace_text(pattern, new):
    return lambda text: re.subn(pattern, lambda _: new, text)


def edits(repo):
    """(file, what it does, edit). Each edit returns the new text and how many places it found."""
    sidebar = KT + "modules/shell/AppSidebar.kt"
    return [
        (sidebar, "logo instead of the Spotube text", replace_call("Text", [r'\btext\s*=\s*"Spotube"'], LOGO)),
        (sidebar, "remove Support Spotube",
         replace_call(r"\w*Item", [r"onClick\s*=\s*\{\s*openSupport\(\)\s*\}", r"\bicon\s*="], "")),
        (KT + "App.kt", "Update button opens this GitHub page",
         replace_text(r'"https://spotube\.org/downloads/?"', f'"https://github.com/{repo}/releases/latest"')),
        ("composeApp/build.gradle.kts", "look for updates on this GitHub page",
         replace_text(r'(?m)^val releasesApiUrl\s*=\s*"[^"\n]*"',
                      f'val releasesApiUrl = "https://api.github.com/repos/{repo}/releases?per_page=50"')),
    ]


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9._-]+", sys.argv[2]):
        sys.exit("Usage: python apply_changes.py <spotube source folder> <owner/repo>")
    root, repo = Path(sys.argv[1]).resolve(), sys.argv[2]
    texts, problems = {}, []
    for name, what, edit in edits(repo):
        path = root / name
        if name not in texts:
            if not path.is_file():
                problems.append(f"{what}: file is gone: {name}")
                continue
            texts[name] = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
        text, found = edit(texts[name])
        if found != 1:
            problems.append(f"{what}: expected one place in {name}, found {found}")
            continue
        texts[name] = text
        print("ok:", what)

    copies = [
        ("assets/icon.ico", "composeApp/icons/stable/icon.ico"),
        ("assets/icon.png", "composeApp/src/commonMain/composeResources/drawable/spotube_logo.png"),
    ]
    for _, target in copies:
        if not (root / target).is_file():
            problems.append(f"icon: file is gone: {target}")
    if problems:
        sys.exit("STOPPED, nothing was changed. Spotube's code is different now:\n- " + "\n- ".join(problems))

    for name, text in texts.items():
        (root / name).write_bytes(text.encode("utf-8"))
    for source, target in copies:
        shutil.copyfile(HERE / source, root / target)
        print("ok: icon", target)
    logo = root / KT / "resources/SmLogo.kt"
    logo.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "assets/SmLogo.kt", logo)
    print("ok: added SmLogo.kt")


if __name__ == "__main__":
    main()
