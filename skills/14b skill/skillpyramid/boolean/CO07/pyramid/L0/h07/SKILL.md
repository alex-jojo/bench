---
name: CO-co07-h07
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**  
If a file is in `sdk/src/` and contains a `v2` directory component **and** ends with `.py`, assign to `@example/quality`. This is supported by trajectory **H07**, where the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` met these criteria and was correctly labeled as quality.  

**Unresolved Alternatives:**  
- Files in `sdk/src/` with `v2` but not `.py` (e.g., `.json`) may fall under a different team.  
- Files in `sdk/tests/` with `v2` and `.py` could also be quality, but this requires further validation.  
- The presence of `generated` or `models` directories (conditions c or e) might override this rule, but no such cases are observed here.  

**Instance-Specific Guidance:**  
Prioritize `v2` + `.py` in `sdk/src/` for `@example/quality`. Default to `@example/core` if none of the conditions apply.
