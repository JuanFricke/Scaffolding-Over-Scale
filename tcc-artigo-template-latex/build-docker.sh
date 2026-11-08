#!/bin/bash
cd "$(dirname "$0")"
docker run --rm -v "$PWD":/work -w /work texlive/texlive:latest bash -c '
pdflatex -interaction=nonstopmode main.tex >/dev/null 2>&1;
bibtex main >/dev/null 2>&1;
pdflatex -interaction=nonstopmode main.tex >/dev/null 2>&1;
pdflatex -interaction=nonstopmode main.tex > build.out 2>&1;
grep -E "^!|Error|Warning: Reference|Citation .* undefined|LaTeX Warning: There were" main.log | sort | uniq -c | head -30;
true'
