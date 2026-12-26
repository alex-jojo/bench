---
name: CO-co01-h16
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/` but does not contain `payments` as the immediate subdirectory, and does not include `generated`, `v2`, `models`, or end with `.py`, the default label `@example/core` is applied.  

**Supporting Trajectory:**  
- **H16**: Path `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` triggered the default `@example/core` because:  
  - `a` failed (no `payments` subdirectory under `sdk/src/`).  
  - `b` failed (path starts with `sdk/src/`, not `sdk/tests/`).  
  - `c`, `d`, `e`, and `f` all failed (no `generated`, `v2`, `models`, or `.py`).  

**Unresolved Alternatives:**  
- No evidence yet confirms whether paths with `sdk/src/` but no `payments`/`generated`/`v2`/`models`/`.py` *always* default to `@example/core`.  
- Other conditions (e.g., presence of `custom` or `codecs` directories) are untested in this context.  

**Instance-Specific Guidance:**  
Default to `@example/core` unless a specific condition (a, b, c, d, e, or f) is explicitly met.
