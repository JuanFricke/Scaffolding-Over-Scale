#!/usr/bin/env python3
"""English versions of the plots of the article (same data, same code, translated labels).

Runs ../../figuras/gerar-figuras.py as it is, changing only the output directory and the
labels, by exact string replacement: every label must be found in the original script, so
this fails loudly if the original changes. Output: PDF files next to this script.

Usage (Python 3.12 or newer; matplotlib is the only dependency):
    uv run --python 3.12 --with matplotlib python3 gerar-figuras-en.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "figuras"            # tcc-artigo-template-latex/figuras
BENCH = FIG.parent.parent / "benchmark"
sys.path.insert(0, str(BENCH))
sys.path.insert(0, str(FIG))

import juizes  # noqa: E402
import linhas  # noqa: E402

# label tables read by the original script at call time
juizes.PT = {"overall": "Overall score", "requirements": "Requirements",
             "conventions": "Conventions", "security": "Security", "tests": "Tests",
             "simplicity": "Simplicity", "readability": "Readability", "scope": "Scope"}
linhas.PT = {"prod": "Production", "test": "Tests", "other": "Other"}

REPLACE = {
    'OUT = HERE / "04-desenvolvimento"': f"OUT = Path({str(HERE)!r})",
    '"✓ todos os testes ocultos passam"': '"✓ all hidden tests pass"',
    '"✗ ao menos um teste oculto falha"': '"✗ at least one hidden test fails"',
    '"Nota geral dos juízes (1 a 5)"': '"Judges\' overall score (1 to 5)"',
    '"Casos de teste novos por execução"': '"New test cases per run"',
    '"Δ médio contra o nível none (pontos na escala de 1 a 5; 70 pares por nível)"':
        '"Mean Δ against the none level (points on the 1-to-5 scale; 70 pairs per level)"',
    '"p < 0,05"': '"p < 0.05"',
    '"p ≥ 0,05"': '"p ≥ 0.05"',
    '("turns", "Turnos")': '("turns", "Turns")',
    '("tokens_in", "Tokens de entrada")': '("tokens_in", "Input tokens")',
    '"variação da mediana contra none (%)"': '"change in the median against none (%)"',
    'f"κ ponderado = ': 'f"weighted κ = ',
    '"linhas inseridas (média)"': '"lines inserted (mean)"',
    '"número: % de testes no código"': '"number: % of tests in the code"',
}

src_path = FIG / "gerar-figuras.py"
src = src_path.read_text(encoding="utf-8")
for old, new in REPLACE.items():
    if src.count(old) != 1:
        raise SystemExit(f"expected exactly one occurrence in gerar-figuras.py: {old!r}")
    src = src.replace(old, new)

exec(compile(src, str(src_path), "exec"), {"__name__": "__main__", "__file__": str(src_path)})
