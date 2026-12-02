---
name: CO-co07-h18
description: |
  The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` meets condition **c** (a directory component is exactly `generated`). However, the submitted label `@example/sdk-tooling` was marked incorrect. This implies the correct team is not mapped to condition **c** as assumed.
---

The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` meets condition **c** (a directory component is exactly `generated`). However, the submitted label `@example/sdk-tooling` was marked incorrect. This implies the correct team is not mapped to condition **c** as assumed. 

**Skill Induction**:  
Observations show that `generated` directories (condition **c**) do not always map to `@example/sdk-tooling`. The feedback rules out this label, suggesting alternative mappings. For instance, `generated` might align with `@example/core` or `@example/quality`, depending on the repository's structure. The evidence does not definitively rule out either, but the incorrect submission indicates that the initial assumption about condition **c**'s mapping is invalid. Future cases involving `generated` directories require re-evaluation of their team assignment, as the current rules may not capture all nuances. 

**Guidance**:  
- Reassess the mapping of `generated` directories (condition **c**) against the labels.  
- Consider additional context, such as the presence of `v2` or `models` (facts **d** and **e**), which might influence team ownership.  
- The default label (`@example/core`) remains a viable option when conditions **a**, **b**, and **c** are unmet.  

**Unresolved Alternative**:  
The correct team for `generated` directories could be `@example/core` or `@example/quality`, but further examples are needed to confirm.
