---
name: CO-co12-h06
description: |
  Provisional Skill
---

### Provisional Skill

**Observation:**  
In trajectory `H06`, the path `sdk/src/payments/v1/custom/codecs/refund_codec.py` (which satisfies **a** and **f**) was correctly labeled `@example/quality`. This establishes that **a AND f** → `@example/quality`.  

**Unresolved Alternatives:**  
- The rule **a AND f** → `@example/quality` is supported by this example, but no other examples are available to confirm or refute it.  
- Other combinations (e.g., **b** → `@example/quality`, **c OR e** → `@example/sdk-tooling`, **d** → `@example/core`, default → `@example/payments`) remain untested and could still apply.  

**Instance-Specific Guidance:**  
For files in `sdk/src/payments` (a) with `.py` filenames (f), label `@example/quality`. For other paths, evaluate **b**, **c**, **d**, **e**, and default rules as per the structure.  

**Caveat:**  
This rule is provisional and based on a single example. Further data is needed to validate or refine it.
