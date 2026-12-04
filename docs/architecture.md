# Cache coherence

Status: planned architecture; implementation and validation pending.

## Data flow

```text
Core requests → private caches → coherence directory → memory
```

## Metrics

Invalidations, misses, writebacks.

## Validation strategy

Use deterministic synthetic workloads, hand-computed reference cases, boundary tests and reproducible parameter sweeps. Distinguish modeled estimates from hardware measurements. Document assumptions and unsupported features before reporting results.
