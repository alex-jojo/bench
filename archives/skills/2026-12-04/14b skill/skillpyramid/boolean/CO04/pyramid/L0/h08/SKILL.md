---
name: CO-co04-h08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
If the path starts with `sdk/tests/` and contains either `generated` or `models` directories, assign to `@example/quality`.  

**Observations from Trajectory H08:**  
- Path: `sdk/tests/orders/v1/generated/models/test_dispatch.py`  
- Conditions met:  
  - **b** (starts with `sdk/tests/`) ✅  
  - **c** (`generated` directory present) ✅  
  - **e** (`models` directory present) ✅  
- **Submitted label**: `@example/sdk-tooling` ❌ (incorrect)  
- **Correct label**: `@example/quality` ✅ (based on `b` + `c`/`e`)  

**Unresolved Alternatives:**  
- No evidence rules out `@example/core` as a default, but the presence of `generated`/`models` in a test path strongly indicates `@example/quality`.  
- `@example/payments` is excluded because the directory after `sdk/tests/` is `orders`, not `payments`.  

**Instance-Specific Guidance:**  
For paths under `sdk/tests/` with `generated` or `models` in their hierarchy, prioritize `@example/quality`. Avoid `@example/sdk-tooling` for such cases.
