---
name: CO-co09-h12
description: |
  **Provisional Skill for Instance-Specific Guidance**
---

**Provisional Skill for Instance-Specific Guidance**  
If a file path starts with `sdk/tests/` (condition **b**) and contains any directory component of `v2`, `models`, or `generated` (conditions **d**, **e**, or **c**), and the filename ends with `.py` (condition **f**), assign it to `@example/sdk-tooling`.  

**Observations from H12**:  
- Path: `sdk/tests/orders/v2/custom/models/test_dispatch.py` satisfies **b** (starts with `sdk/tests/`), **d** (`v2`), **e** (`models`), and **f** (ends with `.py`).  
- The submitted label `@example/core` was incorrect because **b** combined with **d/e/f** triggers **@example/sdk-tooling** (not the default).  

**Unresolved Alternatives**:  
- No evidence rules out `@example/quality` as a fallback if conditions are ambiguous, but the presence of **b** and **d/e/f** strongly implies **sdk-tooling**.  
- Historical feedback for this instance confirms that `@example/core` is invalid here.  

**Future Guidance**:  
Prioritize **b AND (d OR e OR c) AND f** for **@example/sdk-tooling**. Default to **@example/core** only if none of the conditions apply.
