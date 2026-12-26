---
name: CO-co05-h12
description: |
  **Skill:**
---

**Skill:**  
If a file path contains a directory component `models` (fact `e`) but the filename does not end with `.py` (fact `f` is false), and none of the higher-priority conditions (e.g., `a`, `b`, or `c`/`d`/`e` combined with `f`) are met, then the default label `@example/core` is applied.  

**Observations from H12:**  
- Path `sdk/src/orders/v1/custom/models/dispatch.ts` includes `models` (satisfies `e`), but the filename ends in `.ts` (negates `f`).  
- No other conditions (`a`, `b`, or `c`/`d`/`e` combined with `f`) were triggered, so the default `@example/core` was used.  

**Unresolved Alternatives:**  
- The exact conditions for `@example/sdk-tooling` or `@example/quality` are not yet confirmed.  
- The role of `v2` (fact `d`) or `generated` (fact `c`) in combination with other facts remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking for `a` (payments directory), then `b` (tests path), and finally evaluate `c`, `d`, or `e` **only if** the filename is `.py` (fact `f`). If none apply, default to `@example/core`.
