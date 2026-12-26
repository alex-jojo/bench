---
name: CO-co03-h12
description: |
  **Provisional Skill for Path Interpretation**
---

**Provisional Skill for Path Interpretation**  
If the path contains a `models` directory component (fact e) **and** the filename does not end with `.py` (¬f), assign `@example/quality`. This is supported by observation H12, where `sdk/src/orders/v1/custom/models/dispatch.ts` (e=true, f=false) was correctly labeled `@example/quality`.  

**Unresolved Alternatives**  
- The rule for `models` directories may vary for `.py` files (e.g., `@example/core` for `.py` files in `models`).  
- Other conditions (e.g., `sdk/tests/` paths or `generated`/`v2` directories) remain untested in this instance.  

**Instance-Specific Guidance**  
Prioritize checking for `models` in the path and `.py` in the filename. If both are present, default to `@example/core`; if only `models` is present, use `@example/quality`.
