"""W-C8 (R2-D17): kod v005 zamrożony co do zachowania.

Własność (`notes/plans/v006/g3/v006-interfaces.md` §11.3, W-C8): „AST modułów `p3net/v005/` bez docstringów = AST
z commitu `c674c91e`; różnica → błąd”. Decyzja źródłowa: R2-D17 (a) (`notes/plans/v006/g1/v006-g1-decisions.md`,
„R2-D17. Z-7 i ochrona kodu v005”): „test porównuje AST bez docstringów dla wszystkich modułów v005 i kończy się
błędem przy różnicy”.

Porównanie: każdy plik `*.py` pod `implementation/lib/src/p3net/v005/` w drzewie roboczym vs ten sam plik
z `git show c674c91e:<ścieżka>`. Brakujący moduł (jest w commicie, nie ma na dysku) i dodatkowy moduł (jest na dysku,
nie ma w commicie) też są błędem. Komentarze nie wchodzą do AST; docstringi (pierwsza instrukcja-napis modułu,
klasy, funkcji) są usuwane po obu stronach przed porównaniem. Test jest szybki (git + ast, bez danych).
"""

from __future__ import annotations

import ast
import subprocess
from pathlib import Path

import pytest

FROZEN_COMMIT = "c674c91e"
_HERE = Path(__file__).resolve()
# .../implementation/lib/tests/v006/level1/<plik> → parents[5] = korzeń repozytorium
REPO_ROOT = _HERE.parents[5]
V005_REL = "implementation/lib/src/p3net/v005"
V005_DIR = REPO_ROOT / V005_REL


# --- narzędzia ---------------------------------------------------------------------------------------


def _strip_docstrings(tree: ast.AST) -> ast.AST:
    """Usuwa docstring (pierwsza instrukcja będąca stałą napisową) z modułu, klas i funkcji."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                node.body = body[1:]
    return tree


def _normalized_dump(source: str, filename: str) -> str:
    tree = ast.parse(source, filename=filename)
    return ast.dump(_strip_docstrings(tree), annotate_fields=True, include_attributes=False)


def _git(*args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args], capture_output=True, text=True, encoding="utf-8"
    )
    if proc.returncode != 0:
        pytest.fail(f"git {' '.join(args)} nie powiódł się (W-C8 wymaga commitu {FROZEN_COMMIT}): {proc.stderr}")
    return proc.stdout


def _frozen_modules() -> set[str]:
    out = _git("ls-tree", "-r", "--name-only", FROZEN_COMMIT, "--", V005_REL + "/")
    return {ln.strip() for ln in out.splitlines() if ln.strip().endswith(".py")}


def _working_modules() -> set[str]:
    return {
        p.relative_to(REPO_ROOT).as_posix()
        for p in V005_DIR.rglob("*.py")
        if "__pycache__" not in p.parts
    }


def _ast_differences() -> list[str]:
    frozen = _frozen_modules()
    working = _working_modules()
    problems: list[str] = []
    for rel in sorted(frozen - working):
        problems.append(f"brakujący moduł (jest w {FROZEN_COMMIT}, nie ma na dysku): {rel}")
    for rel in sorted(working - frozen):
        problems.append(f"dodatkowy moduł (nie ma go w {FROZEN_COMMIT}): {rel}")
    for rel in sorted(frozen & working):
        old = _git("show", f"{FROZEN_COMMIT}:{rel}")
        new = (REPO_ROOT / rel).read_text(encoding="utf-8")
        if _normalized_dump(old, rel) != _normalized_dump(new, rel):
            problems.append(f"różnica AST (bez docstringów) względem {FROZEN_COMMIT}: {rel}")
    return problems


# --- W-C8 --------------------------------------------------------------------------------------------


def test_W_C8_v005_ast_equals_frozen_commit():
    """W-C8 (R2-D17 a): AST każdego modułu `p3net/v005/` bez docstringów = AST tego pliku z `c674c91e`;
    różnica, brakujący lub dodatkowy moduł → błąd z nazwą pliku."""
    assert V005_DIR.is_dir(), f"brak katalogu {V005_DIR}"
    frozen = _frozen_modules()
    assert frozen, f"commit {FROZEN_COMMIT} nie zawiera modułów {V005_REL} — zła ścieżka lub commit"
    problems = _ast_differences()
    assert not problems, "Kod v005 zmieniony (R2-D17):\n" + "\n".join(problems)


def test_W_C8_comparator_ignores_docstrings_only():
    """W-C8 (R2-D17 a), kontrola komparatora: różnica wyłącznie w docstringach i komentarzach nie jest różnicą
    AST — inaczej test wyżej odrzucałby dozwolone zmiany opisane w R2-D17 („2 pliki z różnicą w docstringu
    lub komentarzu”)."""
    a = '"""Moduł A."""\n# komentarz\ndef f(x):\n    """Opis."""\n    return x + 1\n\nclass C:\n    """K."""\n    y = 2\n'
    b = '"""Inny opis modułu."""\ndef f(x):\n    """Zupełnie inny opis."""\n    return x + 1  # inny komentarz\n\nclass C:\n    y = 2\n'
    assert _normalized_dump(a, "a.py") == _normalized_dump(b, "b.py")


def test_W_C8_comparator_detects_behaviour_change():
    """W-C8 (R2-D17 a), kontrola komparatora: test nie przeszedłby, gdyby własność była fałszywa — zmiana
    stałej, operatora, nazwy lub napisu niebędącego docstringiem daje różnicę AST."""
    base = 'def f(x):\n    """Opis."""\n    return x + 1\n'
    variants = [
        'def f(x):\n    """Opis."""\n    return x + 2\n',
        'def f(x):\n    """Opis."""\n    return x - 1\n',
        'def g(x):\n    """Opis."""\n    return x + 1\n',
        'def f(x, y=0):\n    """Opis."""\n    return x + 1\n',
        'def f(x):\n    """Opis."""\n    s = "napis"\n    return x + 1\n',
    ]
    ref = _normalized_dump(base, "base.py")
    for v in variants:
        assert _normalized_dump(v, "v.py") != ref, v


def test_W_C8_detects_missing_and_extra_modules(monkeypatch):
    """W-C8 (R2-D17 a), kontrola: brakujący i dodatkowy moduł są zgłaszane z nazwą pliku (na podstawionych
    listach modułów, bez zmiany plików na dysku)."""
    import sys

    mod = sys.modules[__name__]
    real_frozen = _frozen_modules()
    some = sorted(real_frozen)[0]
    monkeypatch.setattr(mod, "_working_modules", lambda: (real_frozen - {some}) | {V005_REL + "/_extra.py"})
    problems = mod._ast_differences()
    assert any("brakujący" in p and some in p for p in problems), problems
    assert any("dodatkowy" in p and "_extra.py" in p for p in problems), problems
