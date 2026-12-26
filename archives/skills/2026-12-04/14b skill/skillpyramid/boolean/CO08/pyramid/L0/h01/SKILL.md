---
name: CO-co08-h01
description: |
  **Skill:**
---

**Skill:**  
When a file path includes directories like `v2` or `models` but ends with `.ts` (not `.py`), the third condition `(c OR d OR e) AND f` fails. This triggers the default label, which is **not** `@example/sdk-tooling`. Historical submission H01 incorrectly used `@example/sdk-tooling` for such a case, confirming that the default (likely `@example/core`) applies here.  

**Guidance:**  
- If a file has `v2`/`models` in its path but is not a `.py` file, default to `@example/core` (or another untested label).  
- Avoid assuming `@example/sdk-tooling` unless `f` (`.py`) is true and `c/d/e` is met.  

**Unresolved Alternatives:**  
- The exact default label (e.g., `@example/core` vs. `@example/quality`) is not explicitly confirmed by feedback.  
- Other paths with similar structures may map to different labels depending on untested conditions.
