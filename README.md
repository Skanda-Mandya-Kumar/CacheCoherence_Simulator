# CacheCoherence_Simulator

MESI reference simulator. This is an educational baseline implementation in Python, not a hardware-validated simulator.

## Architecture

A core read or write updates a single shared line's per-core state. Reads downgrade exclusive owners; writes invalidate peers.

```mermaid
flowchart LR
 A[Workload or request] --> B[Architecture model]
 B --> C[State or timing result]
```

## Quick start

Requires Python 3.10+; no third-party dependencies.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/CacheCoherence_Simulator.git
cd CacheCoherence_Simulator
python demo.py
python -m unittest discover -v
```

## Example

```python
from model import MESI
m=MESI(4)
for core,write in [(0,False),(1,False),(1,True),(2,False)]: print(m.access(core,write))
```

## Repository layout

- `model.py`: reference model and public API.
- `demo.py`: executable example; edit inputs to explore behavior.
- `test_model.py`: deterministic reference test.
- `docs/architecture.md`: broader planned architecture and metrics.
- `.github/workflows/tests.yml`: automated unit-test workflow.

## Limitations and future work

No data values, writeback timing, multiple lines or MOESI. No benchmark or hardware validation is claimed. The architecture document describes the broader intended scope, not implemented features.
