---
name: CO-co01-h14
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., satisfies **condition a**), the correct team is **@example/payments**, not @example/quality.  

**Supporting Trajectory ID:** H14  
**Key Evidence:**  
- The path `sdk/src/payments/v1/generated/codecs/refund_codec.py` meets **condition a** (directory after `sdk/src/` is `payments`).  
- The incorrect submission of `@example/quality` was ruled out, confirming that **condition a** maps to `@example/payments`.  

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` directories) might influence team assignment in different cases, but they are not tested here.  
- The default team (if none of the conditions apply) remains unspecified in this example.  

**Future Guidance:**  
For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` unless a higher-priority condition (e.g., `generated` or `models`) explicitly overrides it.
