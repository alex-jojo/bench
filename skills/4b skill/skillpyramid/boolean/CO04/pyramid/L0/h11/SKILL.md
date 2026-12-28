---
name: CO-co04-h11
description: |
  The file path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies **condition a** (directory immediately after `sdk/src/` is `payments`), which maps to the team `@example/payments`. The filename ends with `.ts` (not `.py`), so condition f does not apply. No other conditions (c, d, e) are triggered. The submitted label `@example/core` was incorrect, and the correct team is `@example/payments`.
---

The file path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies **condition a** (directory immediately after `sdk/src/` is `payments`), which maps to the team `@example/payments`. The filename ends with `.ts` (not `.py`), so condition f does not apply. No other conditions (c, d, e) are triggered. The submitted label `@example/core` was incorrect, and the correct team is `@example/payments`.

**Skill:**  
If a file path starts with `sdk/src/payments/`, the team is `@example/payments` (unless overridden by other conditions like `generated`, `v2`, or `models` in ancestor directories).  

**Unresolved Alternative:**  
If the path includes `generated` or `v2` in ancestor directories, the team might shift to `@example/sdk-tooling` or `@example/core`, but this case does not involve such directories.
