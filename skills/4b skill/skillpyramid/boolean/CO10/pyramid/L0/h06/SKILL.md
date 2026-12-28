---
name: CO-co10-h06
description: |
  The team for the file path `sdk/src/payments/v2/custom/models/refund.py` is determined by evaluating the conditions in order: **generated**, **v2**, **models**, and finally the default **payments**. The path contains the directory `v2`, which matches condition **d**, leading to the team `@example/sdk-tooling`.
---

The team for the file path `sdk/src/payments/v2/custom/models/refund.py` is determined by evaluating the conditions in order: **generated**, **v2**, **models**, and finally the default **payments**. The path contains the directory `v2`, which matches condition **d**, leading to the team `@example/sdk-tooling`.

**Skill:**  
If the file path contains a directory named `v2`, the team is `@example/sdk-tooling`. If not, check for `generated` (quality), then `models` (core), and if none, default to `@example/payments`.  

**Unresolved Alternative:**  
If the path includes both `v2` and `generated`, the `v2` condition takes precedence, but the presence of `generated` could override it if the conditions were ordered differently. However, the problem's rules explicitly prioritize `v2` over `generated` in this context.
