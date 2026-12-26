---
name: CO-co03-h20
description: |
  The file path `sdk/src/payments/v1/generated/codecs/refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the team `@example/payments`.
---

The file path `sdk/src/payments/v1/generated/codecs/refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the team `@example/payments`. 

**Skill Induction**:  
The path's structure under `sdk/src/payments/` triggers condition a, which unambiguously assigns the team to `@example/payments`. The submitted label `@example/sdk-tooling` was incorrect because it failed to recognize the `payments` directory in the path. 

**Unresolved Alternatives**:  
- If the path were in `sdk/tests/` (condition b), the team would be `@example/quality`.  
- If the path contained `generated` (condition c), `v2` (d), or `models` (e), those would override condition a. However, in this case, condition a is the first valid rule.  

**Instance-Specific Guidance**:  
Always prioritize condition a when the path starts with `sdk/src/payments/`, as it takes precedence over other conditions.
