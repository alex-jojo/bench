---
name: CO-co01-h08
description: |
  Skill Induction
---

### Skill Induction

**Observation**:  
Trajectory `H08` confirms that a file in `sdk/tests/...` with `generated` and `models` directories maps to `@example/quality`.

**Rule Established**:  
If the path starts with `sdk/tests/` **and** contains `generated` or `models` at any depth, assign to `@example/quality`.

**Unresolved Alternatives**:  
- Could `generated`/`models` in `sdk/src/` (not `tests/`) map to a different team?  
- Does `v2` (present in this path) affect team assignment?  

**Instance-Specific Guidance**:  
Prioritize `@example/quality` for files in `sdk/tests/` with `generated` or `models`. Default to other conditions only if these are absent.  

**Supporting Trajectory**:  
- `H08` (correctly labeled `@example/quality`).
