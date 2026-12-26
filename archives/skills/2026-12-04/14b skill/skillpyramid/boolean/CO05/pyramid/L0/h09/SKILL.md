---
name: CO-co05-h09
description: |
  Skill Induction for Path Labeling
---

### Skill Induction for Path Labeling

**Observations from H09:**
- **Path:** `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`
- **Facts matched:**  
  - `b` (starts with `sdk/tests/`) ✅  
  - `c` (contains `generated`) ✅  
  - `d` (contains `v2`) ✅  
  - `f` (filename ends with `.py`) ✅  
- **Correct label:** `@example/payments`  

**Provisional Rule:**  
If the path **starts with `sdk/tests/`** **and** contains the directory `generated` (fact `c`), the label is `@example/payments`. This overrides the default and other conditions.  

**Key Inference:**  
The combination of `b` (test suite) and `c` (generated code) strongly correlates with `@example/payments` ownership, even if the directory after `sdk/tests/` is not `payments` (fact `a` is false). This suggests that `@example/payments` owns test files in `generated` directories under `sdk/tests/`.  

**Unresolved Alternatives:**  
- Could `@example/quality` own files with `generated` and `v2` (facts `c` and `d`)?  
- Does `@example/sdk-tooling` apply to files ending with `.py` (fact `f`) in `generated`?  

**Instance-Specific Guidance:**  
Prioritize the rule:  
`@example/payments` if `b` (test suite) **and** `c` (generated) are true.  
Otherwise, evaluate other conditions or use the default.  

**Example:**  
For `sdk/tests/models/generated/file.py`, `@example/payments` applies due to `b` and `c`.  
For `sdk/src/payments/file.py`, `@example/payments` applies due to `a`.
