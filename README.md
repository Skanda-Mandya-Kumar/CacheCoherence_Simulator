# CacheCoherence_Simulator

Independent educational implementations in Python and C++17.

## Motivation

My interest in cache architecture made me wonder what happens when two cores keep their own copies of the same data. How does one know when its copy is no longer valid?

## Problem Statement

Private caches can hold stale copies after another core writes.

## Project Objectives

Explore MESI sharing and invalidation in a simplified single-line model.

## Architecture

```text
Core request → MESI transitions → invalidation or sharing.
```

## Repository layout

| Path | Language / purpose |
|---|---|
| model.py | Python reference API |
| demo.py | Python runnable example |
| test_model.py | Python reference tests |
| cpp/main.cpp | Standalone C++17 model and demonstration |
| cpp/CMakeLists.txt | C++ build configuration |
| docs/architecture.md | Broader planned design |
| .github/workflows/tests.yml | Python CI |

## Python

Requires Python 3.10+, standard library only.

```bash
python demo.py
python -m unittest discover -v
```

## C++

Requires a C++17 compiler and optionally CMake 3.16+.

```bash
cmake -S cpp -B build
cmake --build build
./build/simulator
```

Alternatively: `g++ -std=c++17 -O2 cpp/main.cpp -o simulator && ./simulator`.

Run commands from the repository root after cloning. Edit demo.py or cpp/main.cpp to change the example workload. The implementations are independent; no Python/C++ bindings are required.

## Limitations

Single line; no MOESI or writeback timing. Neither benchmarking nor hardware validation is claimed. C++ build execution has not been verified. Broader design features are planned, not implemented.
