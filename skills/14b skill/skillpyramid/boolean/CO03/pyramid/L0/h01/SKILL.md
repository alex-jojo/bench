---
name: CO-co03-h01
description: |
  **Skill for Future Cases:**
---

**Skill for Future Cases:**

When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**. This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories, or `.py` filenames). 

**Evidence from H01:**  
- Path: `sdk/src/payments/v2/generated/codecs/refund_codec.ts`  
- Condition **a** is true (immediately after `sdk/src/` is `payments`).  
- Despite `generated` (c) and `v2` (d) in the path, **a** is evaluated first and determines the label.  

**Unresolved Alternatives:**  
- If a path satisfies **b** (starts with `sdk/tests/`) **and** **a** is false (e.g., `sdk/tests/non-payments/...`), then **b** would apply.  
- If **a** is false and **c**, **d**, or **e** are true **and** **f** is true (e.g., `sdk/src/non-payments/models/file.py`), then **@example/core** or **@example/sdk-tooling** might apply, but this requires further testing.  

**Instance-Specific Guidance:**  
Always prioritize **a** (payments directory) over other conditions. Only consider **c**, **d**, or **e** if **a** is false.
