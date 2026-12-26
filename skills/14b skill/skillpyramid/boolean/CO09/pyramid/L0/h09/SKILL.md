---
name: CO-co09-h09
description: |
  **Skill:**
---

**Skill:**  
If the path does not satisfy condition **a** (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is **not** `payments`), does not satisfy **b** (i.e., does not start with `sdk/tests/`), and does not contain any of **c**, **d**, or **e** (i.e., no `generated`, `v2`, or `models` directories at any depth), **default to `@example/core`**.  

**Observations from Trajectory H09:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`  
- **a** is false (directory after `sdk/src/` is `orders`, not `payments`).  
- **b** is false (starts with `sdk/src/`, not `sdk/tests/`).  
- **c/d/e** are false (no `generated`, `v2`, or `models` directories).  
- **f** is true (ends with `.py`), but **f is not a decision condition**—only **a**, **b**, and **(c/d/e)** are evaluated in order.  

**Unresolved Alternatives:**  
- The presence of `.py` (condition **f**) might suggest `@example/sdk-tooling`, but **f is not a decision rule**.  
- No evidence yet links `v1`, `custom`, or `codecs` to specific teams.  

**Guidance:**  
Stick to the ordered conditions **a → b → (c/d/e)**. If all fail, use the default `@example/core`. Avoid assuming team ownership from filename extensions or unrelated directory names.
