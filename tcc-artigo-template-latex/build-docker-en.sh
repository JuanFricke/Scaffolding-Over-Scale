#!/bin/bash
# Builds the English translation (main-en.tex -> main-en.pdf), same steps as build-docker.sh.
cd "$(dirname "$0")"
docker run --rm -v "$PWD":/work -w /work texlive/texlive:latest bash -c '
pdflatex -interaction=nonstopmode main-en.tex >/dev/null 2>&1;
bibtex main-en >/dev/null 2>&1;
# The ABNT style hardcodes "Disponível em:"; the English build swaps it in the generated .bbl.
sed -i "s/Dispon[^ ]*vel em:/Available at:/g" main-en.bbl;
pdflatex -interaction=nonstopmode main-en.tex >/dev/null 2>&1;
pdflatex -interaction=nonstopmode main-en.tex > build-en.out 2>&1;
grep -E "^!|Error|Warning: Reference|Citation .* undefined|LaTeX Warning: There were" main-en.log | sort | uniq -c | head -30;
true'
