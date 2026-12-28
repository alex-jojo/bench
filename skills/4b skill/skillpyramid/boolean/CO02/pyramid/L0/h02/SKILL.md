---
name: CO-co02-h02
description: |
  The file path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`), which takes precedence over other conditions. The presence of `v2` (condition **d**) and `custom` (not a specified condition) does not override the primary match. The filename ends with `.ts`, but condition **f** (`.py`) is irrelevant here.
---

The file path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` satisfies condition **a** (the directory immediately after `sdk/src/` is `payments`), which takes precedence over other conditions. The presence of `v2` (condition **d**) and `custom` (not a specified condition) does not override the primary match. The filename ends with `.ts`, but condition **f** (`.py`) is irrelevant here. 

**Skill:**  
The team is determined by the first matching condition: if the path starts with `sdk/src/payments/` (condition **a**), the team is `@example/payments`. Other conditions (e.g., `v2`, `generated`, or `.py`) are secondary and do not override the primary match.  

**Unresolved Alternative:**  
If the path were `sdk/src/payments/generated/models/file.py`, condition **c** (directory `generated`) and **e** (directory `models`) would conflict with **a**, but **a** still takes precedence. However, this scenario is not applicable here.  

**Instance-Specific Guidance:**  
Always prioritize condition **a** first. If `sdk/src/payments/` is present, the team is `@example/payments`, regardless of deeper directories or file extensions.
