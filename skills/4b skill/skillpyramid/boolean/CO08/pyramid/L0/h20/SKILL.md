---
name: CO-co08-h20
description: |
  The correct team for the file path `sdk/src/payments/v1/generated/codecs/refund_codec.ts` is determined by evaluating the conditions in the following order: **c (generated directory)**, **d (v2 directory)**, **e (models directory)**, and finally the default **a (payments module)**.
---

The correct team for the file path `sdk/src/payments/v1/generated/codecs/refund_codec.ts` is determined by evaluating the conditions in the following order: **c (generated directory)**, **d (v2 directory)**, **e (models directory)**, and finally the default **a (payments module)**. 

- **Condition c (generated)** is satisfied because the path contains a `generated` directory component. This condition takes precedence, mapping to the team `@example/quality`. 
- Other conditions (d, e) are false, and the default (a) is not used since c is true.

**Skill:**  
The presence of a `generated` directory component (condition c) maps to `@example/quality`, overriding other conditions. This is confirmed by the example where `generated` in the path correctly identifies the team as `@example/quality`. 

**Unresolved Alternative:**  
If the path had no `generated` directory but did contain `v2` (d) or `models` (e), those conditions would map to other teams, but the evidence here confirms `generated` is the correct trigger.
