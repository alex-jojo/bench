---
name: CO-co04-h13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., condition **a** is true), assign the label `@example/payments`. This is supported by trajectory **H13**, where the path `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` triggered condition **a** and was correctly labeled `@example/payments`.  

**Unresolved Alternatives:**  
- If condition **a** is false but **b** (path starts with `sdk/tests/`) and **c**, **d**, or **e** (e.g., `generated`, `v2`, `models`) are true, the label might instead be `@example/sdk-tooling`.  
- If none of **a**, **b**, or **f** (`.py` file) apply, the default label `@example/quality` would be used.  

**Instance-Specific Guidance:**  
Prioritize condition **a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) first. Only evaluate other conditions if **a** is false.
