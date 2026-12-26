---
name: CO-co11-h09
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observations from H09**  
If a path starts with `sdk/tests/` **and** contains any of the directory components `generated`, `v2`, or `models` **and** ends with `.py`, it maps to `@example/sdk-tooling`.  

**Evidence**  
- The path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies:  
  - `b` (starts with `sdk/tests/`)  
  - `c` (contains `generated`)  
  - `d` (contains `v2`)  
  - `f` (ends with `.py`)  
- The submitted label `@example/sdk-tooling` was confirmed correct.  

**Unresolved Alternatives**  
- Other combinations of `c`, `d`, `e`, and `f` under `b` (e.g., `models` without `v2`) might also map to `@example/sdk-tooling`, but this is untested.  
- Paths under `sdk/src/` with `payments` (condition `a`) map to `@example/payments`, but this is not confirmed here.  

**Instance-Specific Guidance**  
Prioritize the rule:  
> `b AND (c OR d OR e) AND f → @example/sdk-tooling`  
If this condition is unmet, defer to other rules (e.g., `a → @example/payments`, `e AND f → @example/core`, or default to `@example/quality`).
