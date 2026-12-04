---
name: CO-co04-h09
description: |
  Skill:
---

### Skill:  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` regardless of deeper directories like `v2`, `generated`, or file extensions like `.py`.  

**Supporting Evidence**:  
- Trajectory **H09** confirms that `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` maps to `@example/payments` (correct feedback).  
- Rule **a** explicitly states that the directory immediately after `sdk/src/` or `sdk/tests/` being `payments` determines the module, overriding other path components.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., `generated` or `v2`) influencing the label, but **a** takes precedence in this case.  
- The team for paths outside `payments` (e.g., `sdk/tests/core/`) remains unspecified.
