---
name: CO-co11-h06
description: |
  **Skill:**
---

**Skill:**  
If the file is in the `payments` module (`a` is true) **and** the filename is not a `.py` file (`¬f`), default to `@example/core` unless another condition explicitly overrides it.  

**Evidence:**  
- Trajectory **H06** confirms this: the path satisfies `a` (payments module) but not `f` (filename is `.ts`), leading to the default `@example/core`.  
- No other conditions (e.g., `b`, `c`, or `d`) are met, so the default applies.  

**Unresolved Alternatives:**  
- Could `c` (generated) or `d` (v2) override this in other cases? Not ruled out by this single example.  
- The presence of `generated` in the path might imply `@example/sdk-tooling` in other contexts, but this requires further data.  

**Instance-Specific Guidance:**  
Prioritize the default `@example/core` for `payments`-module files that are not `.py` unless another condition (e.g., `b`, `c`, or `d`) is explicitly satisfied.
