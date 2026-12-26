---
name: CO-co04-h12
description: |
  **Skill:**
---

**Skill:**  
If a file path includes the `generated` directory **and** ends with `.py`, assign to `@example/sdk-tooling`.  

**Observations from H12:**  
- Path: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`  
  - Contains `generated` (fact **c**)  
  - Ends with `.py` (fact **f**)  
  - Neither `payments` (fact **a**) nor `sdk/tests/` (fact **b**) apply  
- **Condition 3** (c OR d OR e) AND f is satisfied, mapping to `@example/sdk-tooling`  
- Submission of `@example/quality` was incorrect, confirming `@example/sdk-tooling` is correct here  

**Unresolved Alternatives:**  
- No evidence yet links `generated` + `.py` to `@example/core` or `@example/quality`  
- Further examples may refine whether `v2` (d) or `models` (e) influence team assignments differently.  

**Instance-Specific Guidance:**  
Prioritize `generated` + `.py` for `@example/sdk-tooling`. Avoid assuming `@example/quality` for files in `sdk/src/` unless `sdk/tests/` is explicitly present.
