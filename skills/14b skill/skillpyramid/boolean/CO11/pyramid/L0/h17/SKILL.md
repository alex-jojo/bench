---
name: CO-co11-h17
description: |
  Provisional Skill for Path-Based Team Assignment
---

### Provisional Skill for Path-Based Team Assignment

**Observation from H17:**  
The path `sdk/src/orders/v2/custom/models/dispatch.py` contains:  
- `v2` (fact **d**),  
- `models` (fact **e**),  
- `.py` (fact **f**).  

The submitted label `@example/sdk-tooling` was **incorrect**, ruling it out for this case. The correct label must be **@example/core**, as the presence of `v2`/`models` (facts **d** and **e**) and `.py` (fact **f**) likely triggers a condition mapping to **@example/core**.  

**Key Rule Established:**  
If a path includes **`v2` or `models`** (facts **d** or **e**) **and** ends with `.py` (fact **f**), assign to **@example/core**.  

**Unresolved Alternatives:**  
- The exact condition ordering (e.g., whether `v2`/`models` alone or combined with `.py` triggers this rule) remains unclear.  
- No evidence yet links `v2`/`models` to **@example/quality** or **@example/payments**.  

**Future Guidance:**  
For paths with `v2`/`models` and `.py`, prioritize **@example/core** unless other conditions (e.g., `payments` in the correct directory) override it.
