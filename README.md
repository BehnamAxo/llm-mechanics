# LLM Mechanics

Exploring the internal mechanics of large language models through first-principles
implementations, engineering experiments, and research.

This is a long-term Python and PyTorch engineering project focused on understanding
how language models work, from mathematical foundations to the systems that execute
them. Understanding takes priority over convenience; correctness comes before
optimization, and performance claims require measurement.

**Current state:** package scaffolding, development tooling, an import smoke test,
and CPU-only CI. No tokenizers, attention mechanisms, models, or training pipelines
have been implemented yet.

## Technical scope

Planned areas of study include tokenization and vocabulary construction; token and
positional embeddings; attention and transformer architectures; pretraining,
fine-tuning, and optimization; text generation and KV caching; quantization; GPU
programming and custom kernels; distributed training and inference; ML compilers,
computational graphs, and hardware acceleration; benchmarking; paper reproduction;
and original research experiments. These are directions for gradual growth, not
implemented capabilities. Other languages and tools will be added when justified
by concrete engineering requirements.

## Repository layout

| Path | Responsibility |
| --- | --- |
| `src/llm_mechanics/` | Reusable, importable implementations |
| `src/llm_mechanics/tokenization/` | Tokenizers, vocabularies, encoding and decoding |
| `src/llm_mechanics/embeddings/` | Token and positional representations |
| `src/llm_mechanics/attention/` | Self-attention, causal and multi-head attention |
| `src/llm_mechanics/models/` | Complete architectures built from reusable components |
| `src/llm_mechanics/training/` | Training loops, losses, optimizers, and fine-tuning |
| `src/llm_mechanics/inference/` | Generation, decoding, caching, and optimization |
| `src/llm_mechanics/kernels/` | Future low-level kernels and hardware-oriented code |
| `experiments/` | Exploratory implementations and controlled experiments |
| `benchmarks/` | Reproducible timing and resource measurements, curated results |
| `research/` | Notes, paper analyses, findings, and technical documentation |
| `notebooks/` | Interactive exploration and visualization |
| `tests/` | Automated correctness and regression tests |
| `data/` | Ignored local datasets and processed data |
| `checkpoints/` | Ignored local weights and training checkpoints |
| `.github/workflows/ci.yml` | Python 3.12 CPU-only lint, format, and test checks |

Empty work areas contain `.gitkeep` files. Put large benchmark artifacts in
`benchmarks/artifacts/` and generated experiment output in `outputs/` or `runs/`;
these are ignored. Keep reproducibility configurations, source code, research notes,
and curated benchmark summaries outside ignored output directories. Dataset and
checkpoint provenance belongs in versioned research notes, not only in `data/`.

## Development setup

Prerequisites: Git and Python 3.11 or later with `venv` and pip. Python 3.12 is the
initial CI target and recommended starting point. A CPU is sufficient; no CUDA
installation, GPU, dataset, model weights, or service credentials are required.
Available PyTorch wheels depend on your Python version, OS, and architecture; see
the [official installation selector](https://pytorch.org/get-started/locally/).

### Windows PowerShell

From the repository directory:

```powershell
Set-Location C:\Workspace\llm-mechanics
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -e ".[dev]"
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in place of
`python` in all subsequent commands; changing execution policy is unnecessary.
All installations belong in this environment, not the system Python.

### macOS / Linux

From the repository directory (use `python3.12` if `python3` selects another version):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Install PyTorch for your platform before installing the project:

```bash
# Linux: explicitly select CPU-only wheels.
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu

# macOS: use the standard wheel, which supports CPU execution.
python -m pip install torch
```

Run only the PyTorch command for your OS, then:

```bash
python -m pip install -e ".[dev]"
```

Editable installation makes changes under `src/` available to imports immediately.
Run the install command again after changing project metadata or dependencies.
Runtime dependencies are intentionally unpinned at this stage; that does not imply
every release combination has been tested. Record resolved versions for experiments
that need to be reproduced.

The minimal environment does not include NumPy. Some PyTorch builds warn about
unavailable NumPy support on import; native CPU tensor operations still work.
Install NumPy in the virtual environment if an experiment needs NumPy conversion.

### Optional notebooks

With the environment active:

```bash
python -m pip install -e ".[dev,notebooks]"
python -m jupyterlab
```

This adds JupyterLab, a Python kernel, and Matplotlib for visualization. Select the
project environment as the notebook kernel. Review outputs before committing them
to avoid storing large arrays, private data, or credentials.

## Quality checks

With the environment active and the package installed:

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
```

To apply formatting, run `python -m ruff format .`. CI runs these same checks on
pushes and pull requests using Python 3.12 and CPU-only PyTorch. The initial test
checks the installed package import without modifying `sys.path`.

Ruff checks common Python errors, imports, likely bugs, and Python modernization
opportunities. There is no separate static type checker configured yet.

## Engineering and research conventions

- Use descriptive names, small modules, type annotations on public interfaces,
  and docstrings that explain intent, assumptions, or limitations.
- Document tensor shapes, axis meanings, dtypes, and device assumptions where
  relevant. Connect implementations to equations and derivations in research notes.
- Keep reusable code in `src/`; keep exploratory code in experiments and notebooks.
  Introduce abstractions only when existing implementations need them.
- Give experiments configurable random seeds. Record the hypothesis, command,
  configuration, code revision, resolved dependencies, data provenance, hardware,
  and results. Seeds alone do not guarantee determinism across devices or versions.
- Test shapes, numerical correctness, gradients, masking, supported determinism,
  edge cases, reference comparisons, and device compatibility as components arrive.
- Measure before optimizing. Record warm-up, repetitions, synchronization where
  needed, resource use, and uncertainty for benchmarks. Add performance regression
  checks only when the measurement environment can support meaningful comparisons.
- Keep claims proportional to evidence, including negative findings. Prefer simple,
  reproducible experiments over anecdotal results or speculative infrastructure.

Generated datasets, weights, checkpoints, common credential files, and local
environment files are ignored. `.env.example` may contain sanitized examples only.
Ignore rules cannot recognize every secret or arbitrary large file: review the
staged diff before committing.

## Acknowledgments

Sebastian Raschka's *Build a Large Language Model (From Scratch)* is the initial
educational resource. This project is organized around technical concepts and
engineering questions, independently of the book's chapter structure. Future work
will include other literature, paper reproductions, and original experiments.

## License

[MIT](LICENSE), copyright (c) 2026 Behnam Amiri.
