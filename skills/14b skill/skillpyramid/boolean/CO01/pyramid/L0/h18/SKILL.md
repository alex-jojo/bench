---
name: CO-co01-h18
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` and ends with `.py`, assign to `@example/payments`.  

**Observations from H18:**  
- Path: `sdk/src/payments/v2/custom/codecs/refund_codec.py` satisfies condition **a** (directory after `sdk/src/` is `payments`) and **f** (filename ends with `.py`).  
- The incorrect submission `@example/sdk-tooling` likely prioritized condition **d** (presence of `v2`) over **a**.  
- Correct label is `@example/payments` because **a** and **f** take precedence in the ordered conditions.  

**Unresolved Alternatives:**  
- No explicit rule excludes `@example/core` or `@example/quality` in this case.  
- Future cases must confirm if `v2` or `generated/models` override **a**.  

**Instance-Specific Guidance:**  
Prioritize **a** (payments module) and **f** (Python file) for `@example/payments`. Avoid assuming `v2` implies `@example/sdk-tooling` without explicit rules.
