---
name: CO-co10-h20
description: |
  The file path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies **Condition a** because the directory immediately after `sdk/src/` is `payments`. This directly maps to the team `@example/payments` without needing to evaluate other conditions (e.g., `v2`, `models`, or `.py` filename rules).
---

The file path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies **Condition a** because the directory immediately after `sdk/src/` is `payments`. This directly maps to the team `@example/payments` without needing to evaluate other conditions (e.g., `v2`, `models`, or `.py` filename rules). 

**Skill**: If the path starts with `sdk/src/payments/`, the team is `@example/payments`.  
**Unresolved alternative**: If the path contains `v2` or `generated` directories at any depth, the team might shift to `@example/sdk-tooling` (though this case does not apply here).  
**Instance-specific guidance**: Prioritize `payments` when the path begins with `sdk/src/payments/`, regardless of subsequent directories or filenames.
