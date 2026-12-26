---
name: CO-co06-h02
description: |
  **Skill:**
---

**Skill:**  
When a file path contains `generated`, `v2`, or ends with `.py` (i.e., satisfies **c**, **d**, or **f**), the team is **@example/sdk-tooling**, not **@example/payments**.  

**Observations from H02:**  
- Path: `sdk/src/orders/v2/generated/codecs/dispatch_codec.py`  
- **a** (immediate `payments` directory after `sdk/src/`) is **false** (directory is `orders`).  
- **b** (starts with `sdk/tests/`) is **false**.  
- **c** (`generated` in path) and **d** (`v2` in path) are **true**, triggering **condition 3** (c/d/e/f).  
- **f** (ends with `.py`) is also **true**, reinforcing the same conclusion.  

**Unresolved Alternatives:**  
- The presence of `v2` and `generated` might ambiguously suggest a versioning or code generation tool, but the rules explicitly map these to **@example/sdk-tooling**.  
- **@example/core** is only used if **none** of the conditions are met (e.g., no `generated`, `v2`, or `.py`).  

**Instance-Specific Guidance:**  
- Avoid assuming `payments` ownership based on `v2` or `generated`; these are **sdk-tooling** markers.  
- Focus on **a** (payments dir), **b** (tests dir), and **c/d/e/f** (generated, v2, models, .py) in order.
