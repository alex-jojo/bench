---
name: CO-co10-h01
description: |
  The path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` satisfies **condition a** (directory immediately after `sdk/src/` is `payments`) and **condition d** (directory component `v2`). However, since **condition a** is evaluated first and is true, the team is determined by **a**.
---

The path `sdk/src/payments/v2/custom/codecs/refund_codec.ts` satisfies **condition a** (directory immediately after `sdk/src/` is `payments`) and **condition d** (directory component `v2`). However, since **condition a** is evaluated first and is true, the team is determined by **a**. 

**Skill:**  
If the path starts with `sdk/src/payments/` (regardless of deeper directories), the team is `@example/payments`. If `v2` appears in the directory structure, it does not override this rule.  

**Unresolved alternative:**  
A file in `sdk/src/payments/` with a `.py` extension (condition f) might belong to a different team, but this case uses a `.ts` file, so the default applies.  

**Instance-specific guidance:**  
Always check condition a first. If `payments` is a direct child of `sdk/src/`, the team is `@example/payments` regardless of other conditions.
