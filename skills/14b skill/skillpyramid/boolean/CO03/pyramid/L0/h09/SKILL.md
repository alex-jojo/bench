---
name: CO-co03-h09
description: |
  **Skill:**
---

**Skill:**  
If a file path includes `generated` or `v2` directories **and** ends with `.py`, it belongs to `@example/sdk-tooling`. Otherwise, if the path starts with `sdk/src/payments` or `sdk/tests/payments`, assign to `@example/payments`. Default to `@example/quality` for all other cases.  

**Observation:**  
In trajectory H09, the path `sdk/src/payments/v2/generated/codecs/refund_codec.py` meets **c (generated)**, **d (v2)**, and **f (.py)**. The first condition (`c OR d AND f`) is true, so the correct team is `@example/sdk-tooling`, not `@example/payments`. The submission was incorrect because it prioritized `a` (payments directory) over the earlier condition involving `generated`/`v2` and `.py`.  

**Unresolved Alternatives:**  
- Could `e (models)` override other conditions if present? Not tested here.  
- Does `b (sdk/tests/)` ever take precedence? Not applicable in this case.  

**Future Guidance:**  
Prioritize conditions involving `generated`, `v2`, and `.py` before evaluating `a` (payments). Default to `@example/quality` only if none of the above apply.
