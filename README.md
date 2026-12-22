# Scaffolding Over Scale

**Evaluating Repository-Level Harnesses to Maximize Output Quality in Constrained LLMs**

Final undergraduate project (TCC) in Computer Science at UNIJUÍ, by Juan Paulo Fricke, advised by Adão Eurides de Souza Filho. Presented on December 17, 2026.

<details>
<summary><strong>Versão em português (pt-BR)</strong></summary>

<br>

**Estrutura em vez de escala: avaliação de *harnesses* em nível de repositório para maximizar a qualidade da saída de LLMs restritos**

Trabalho de Conclusão de Curso em Ciência da Computação na UNIJUÍ, de Juan Paulo Fricke, orientado por Adão Eurides de Souza Filho. Apresentado em 17 de dezembro de 2026.

### Ler o artigo

- [Artigo original em português (PDF)](Scaffolding%20over%20scale%20-%20pt-br.pdf)
- [Tradução para o inglês, gerada por IA (PDF)](Scaffolding%20over%20scale%20-%20en%20-%20ai%20translation.pdf): em caso de divergência, vale o original em português.

### O que o trabalho pergunta

Agentes de código operam em repositórios que carregam a própria estrutura de apoio: regras sempre ativas (`AGENTS.md`, `CLAUDE.md`), *skills* lidas sob demanda e configuração de ferramentas. O trabalho pergunta se um *harness* desse tipo compensa a escala do modelo em tarefas reais.

Para responder, foi construído um *benchmark* de ablação que reproduz 14 tarefas derivadas de *pull requests* de uma aplicação Laravel privada, com os testes do próprio PR como oráculo oculto. Seis modelos executaram as 14 tarefas em quatro níveis cumulativos de *harness*, em *sandbox* Docker, com uma repetição (336 células, 309 execuções avaliadas).

### Resultados

- **Taxa de acerto:** quatro modelos resolveram 95% ou mais das tarefas já sem *harness*, e nenhum nível alterou o *pass@1* (McNemar exato, *p* = 1,0 em 70 pares por nível).
- **Custo:** o custo por execução subiu com o *harness*.
- **Qualidade:** a nota geral dos juízes subiu de +0,31 a +0,34 (*p* < 0,001), a de convenções de +0,46 a +0,52 e a de testes de +0,60 a +0,87, com cerca de dez casos de teste a mais por execução. Requisitos, segurança e escopo não mudaram.

Nesta amostra, a escala explica a taxa de acerto e o *harness* explica parte da qualidade: ele muda como o código é escrito, não se a tarefa é resolvida.

### Estrutura do repositório

| Caminho | Conteúdo |
| --- | --- |
| `tcc-artigo-template-latex/` | Fontes LaTeX do artigo: `main.tex` (português) e `main-en.tex` com `en/` (tradução) |
| `benchmark/tasks/` | Enunciados das tarefas |
| `benchmark/harness/v1/` | Cópia redigida do *harness* estudado |
| `benchmark/bin/` | Scripts de preparação e avaliação |
| `benchmark/orchestrator/` | Orquestrador da matriz modelo × tarefa × nível |
| `benchmark/quality/` | Análise de qualidade de código em três camadas |
| `benchmark/runs/` | Resultados e registros da rodada |

### Compilar o artigo

Dentro de `tcc-artigo-template-latex/`, com Docker (sem instalar TeX):

```bash
./build-docker.sh
```

```bash
./build-docker-en.sh
```

O primeiro gera `main.pdf` (português) e o segundo, `main-en.pdf` (inglês). Com TeX instalado, `./build-latex.sh` compila a versão em português.

### Reproduzir o benchmark

As tarefas reproduzem *pull requests* do repositório `PegaFila/PegaFilaWeb`, que é **privado**. Os enunciados, os scripts e a cópia do *harness* são públicos aqui, mas os commits das tarefas não: executar o *benchmark* exige acesso de leitura a esse repositório. Sem esse acesso, o artigo, os enunciados, o *harness* e os resultados continuam legíveis, mas a avaliação não pode ser refeita.

O protocolo está em [`benchmark/README.md`](benchmark/README.md), o orquestrador em [`benchmark/orchestrator/README.md`](benchmark/orchestrator/README.md) e a análise de qualidade em [`benchmark/quality/README.md`](benchmark/quality/README.md). O que foi removido da cópia pública está em [`benchmark/REDACTIONS.md`](benchmark/REDACTIONS.md).

### Limitações

Uma repetição por célula, 14 tarefas de um único repositório privado e efeito de teto no *pass@1*. Nada aqui generaliza para outros repositórios, linguagens ou *harnesses*.

</details>

## Read the article

| Version | File |
| --- | --- |
| Portuguese (original) | [Scaffolding over scale - pt-br.pdf](Scaffolding%20over%20scale%20-%20pt-br.pdf) |
| English (AI translation) | [Scaffolding over scale - en - ai translation.pdf](Scaffolding%20over%20scale%20-%20en%20-%20ai%20translation.pdf) |

The English version was translated by an AI model (Claude, by Anthropic) and has the same numbers, tables and figures as the original. If the two differ, the Portuguese original prevails.

## What this work asks

Coding agents increasingly work in repositories that ship their own scaffolding: always-on rules (`AGENTS.md`, `CLAUDE.md`), skills read on demand and tool configuration. This work asks whether such a repository-level harness can compensate for model scale on real tasks, and which layer of the harness carries the effect.

To answer it, an ablation benchmark replays 14 tasks derived from pull requests of a private Laravel application, using each PR's own tests as a hidden oracle. Six models ran the 14 tasks at four cumulative harness levels, each run in a Docker sandbox, with one repetition: 336 cells, of which 309 were evaluated.

| Level | What the agent finds in the repository |
| --- | --- |
| `none` | Nothing (control) |
| `agents` | `AGENTS.md` and `CLAUDE.md`, the always-on rules |
| `skills` | `agents` plus `ai/` (skills, commands, rules and templates, read on demand) |
| `full` | `skills` plus `opencode.json` and `.claude/settings.json` (instructions and LSP) |

Models: Claude Sonnet 5.5, Claude Haiku 5.5, Muse Spark 1.3, DeepSeek v4.1 flash, Beam (incomplete, 29 of 56 cells) and a local gpt-oss-20b.

Code quality was measured in three layers: static analysis, ten convention rules taken from the repository's own `AGENTS.md`, and up to three blind LLM judges per change (836 reviews).

## Results

- **Pass rate:** four models solved 95% or more of the tasks with no harness at all, and no level changed pass@1 detectably (exact McNemar, *p* = 1.0 over 70 pairs per level).
- **Cost:** the cost per run rose with the harness.
- **Quality:** the judges' overall score rose by +0.31 to +0.34 (*p* < 0.001), the conventions score by +0.46 to +0.52 and the tests score by +0.60 to +0.87, with about ten more test cases per run. Requirements, security and scope did not change.

In this sample, scale explains the pass rate and the harness explains part of the quality: it changes how the code is written, not whether the task gets solved.

## Repository layout

| Path | Contents |
| --- | --- |
| `tcc-artigo-template-latex/` | LaTeX sources of the article: `main.tex` (Portuguese) and `main-en.tex` with `en/` (translation) |
| `benchmark/tasks/` | Task statements |
| `benchmark/harness/v1/` | Redacted snapshot of the harness under study |
| `benchmark/bin/` | Preparation and grading scripts |
| `benchmark/orchestrator/` | Orchestrator of the model × task × level matrix |
| `benchmark/quality/` | Three-layer code-quality analysis |
| `benchmark/runs/` | Results and records of the round |

## Building the article

From `tcc-artigo-template-latex/`, with Docker (no local TeX needed):

```bash
./build-docker.sh
```

```bash
./build-docker-en.sh
```

The first writes `main.pdf` (Portuguese) and the second writes `main-en.pdf` (English). With a local TeX installation, `./build-latex.sh` builds the Portuguese version.

The plots are generated from the data in `benchmark/runs/` by `figuras/gerar-figuras.py`, and `en/figuras/gerar-figuras-en.py` produces the same plots with English labels. Both need Python 3.12 or newer and matplotlib.

## Reproducing the benchmark

The tasks replay pull requests of `PegaFila/PegaFilaWeb`, which is a **private** repository. The task statements, the scripts and the harness snapshot are public here, but the task commits are not, so running the benchmark requires read access to that repository. Without it, the article, the statements, the harness and the results remain readable, but the evaluation cannot be rerun.

- [`benchmark/README.md`](benchmark/README.md): design, protocol and requirements
- [`benchmark/orchestrator/README.md`](benchmark/orchestrator/README.md): running the matrix
- [`benchmark/quality/README.md`](benchmark/quality/README.md): the code-quality analysis
- [`benchmark/REDACTIONS.md`](benchmark/REDACTIONS.md): what was removed from the public copy

## Limitations

One repetition per cell, 14 tasks from a single private repository and a ceiling effect on pass@1. Nothing here generalizes to other repositories, languages or harnesses.

## Credits

The article is written on the UNIJUÍ TCC article template for LaTeX by Prof. Eldair F. Dornelles: <https://github.com/dornelles/tcc-artigo-template-latex>.
