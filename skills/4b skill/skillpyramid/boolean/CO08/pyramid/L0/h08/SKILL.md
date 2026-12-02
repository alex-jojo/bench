---
name: CO-co08-h08
description: |
  The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` meets condition **c** (a directory component is exactly `generated`) and **d** (a directory component is exactly `v2`). However, the conditions are evaluated in order: **a**, **b**, **c**, and only the first true condition is used. Since **a** and **b** are false, **c** is the first true condition. The team associated with **c** is `@example/core`, which is the correct label. The user's submission of `@example/quality` was incorrect because it did not match the first applicable condition.
---

The file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` meets condition **c** (a directory component is exactly `generated`) and **d** (a directory component is exactly `v2`). However, the conditions are evaluated in order: **a**, **b**, **c**, and only the first true condition is used. Since **a** and **b** are false, **c** is the first true condition. The team associated with **c** is `@example/core`, which is the correct label. The user's submission of `@example/quality` was incorrect because it did not match the first applicable condition.

**Skill:**  
The team is determined by the first true condition in the order: **a** (payments), **b** (tests), **c** (generated), and the default. If **c** is true, the team is `@example/core`.  

**Instance-specific guidance:**  
- **c** (generated) takes precedence over **d** (v2) in this case.  
- The filename ending in `.py` (condition **f**) is irrelevant here since **c** is already satisfied.  
- The correct team for **c** is `@example/core`.  

**Unresolved alternative:**  
If **d** (v2) were the first true condition, the team would be `@example/sdk-tooling`, but **c** is prioritized.
