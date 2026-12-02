---
name: CO-co11-h02
description: |
  The observations establish that when a directory component is exactly `v2`, the team is `@example/sdk-tooling`. This is supported by the example path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`, where the presence of `v2` in the directory hierarchy directly maps to the correct label.
---

The observations establish that when a directory component is exactly `v2`, the team is `@example/sdk-tooling`. This is supported by the example path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`, where the presence of `v2` in the directory hierarchy directly maps to the correct label. 

**Skill:**  
If any directory component in the path is exactly `v2`, the team is `@example/sdk-tooling`. This is the first condition evaluated, overriding other potential rules like `sdk/tests/` (quality) or `payments` (payments). The example confirms this mapping, though the exact condition ordering (e.g., `v2` > `tests` > `payments`) remains untested for other paths. 

**Unresolved Alternative:**  
The rule for `v2` might not apply universally, but the example confirms its validity in this context. Other paths with `v2` may require further validation.
