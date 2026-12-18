---
name: CO-co03-h04
description: |
  The observations indicate that the path `sdk/src/payments/v2/custom/codecs/refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the `@example/payments` team. However, the submitted label `@example/quality` was marked incorrect, confirming that **condition a** is the correct rule here.
---

The observations indicate that the path `sdk/src/payments/v2/custom/codecs/refund_codec.py` satisfies **condition a** (the directory immediately after `sdk/src/` is `payments`). This directly maps to the `@example/payments` team. However, the submitted label `@example/quality` was marked incorrect, confirming that **condition a** is the correct rule here. 

**Skill Induction**:  
When a path starts with `sdk/src/payments/`, the team is always `@example/payments` (condition a). This overrides other conditions (e.g., `@example/quality` for tests). The presence of `v2` or other subdirectories does not affect this rule. **Unresolved**: The example does not test cases involving `generated`, `models`, or `.py` filenames, so their mapping remains untested.  

**Instance Guidance**:  
Prioritize `condition a` for paths in `sdk/src/payments/` or `sdk/tests/payments/`. Avoid assuming test-related teams (`@example/quality`) for `src` directories.
