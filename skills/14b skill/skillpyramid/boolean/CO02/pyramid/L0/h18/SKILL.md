---
name: CO-co02-h18
description: |
  Skill for Future Cases
---

### Skill for Future Cases
If the file path starts with `sdk/tests/`, assign it to **@example/quality**. This is supported by trajectory **H18**, where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` was correctly labeled as quality. 

**Unresolved Alternatives**:  
- The presence of `generated`, `v2`, or `payments` directories might suggest other teams (e.g., tooling or core), but the feedback confirms that `sdk/tests/` takes precedence here.  
- No evidence yet rules out other conditions (e.g., `generated` or `v2`) overriding this rule in different contexts.  

**Instance-Specific Guidance**:  
Prioritize the `sdk/tests/` prefix for quality ownership unless contradicted by explicit feedback.
