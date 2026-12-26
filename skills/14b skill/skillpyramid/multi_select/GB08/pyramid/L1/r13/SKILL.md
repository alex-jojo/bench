---
name: multi-select-gb08-r13
description: |
  Skill: Gift Box Packing Policy with Reused Cushioning Logic
---

### Skill: Gift Box Packing Policy with Reused Cushioning Logic

#### Applicability Rules
- **Item `c` (Birthday card)**: Always required if `birthday` is true.  
  *Observation from R13: The order had `birthday: true`, but the box lacked `c`, contributing to task failure. This confirms `c` is mandatory for birthdays.*
- **Item `e` (Decorative ribbon)**: Always required if `gift_wrap` is true.  
  *Observation from R13: The order had `gift_wrap: true`, but the box lacked `e`. This omission likely caused task failure.*
- **Item `f` (Extra cushioning pad)**: Delegated to [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f for courier delivery]
- **Items `a` (Tea), `b` (Cookies), `x` (Brand sticker), `y` (Coaster)**: No evidence of inclusion rules.  
  *Observation from R13: `a` and `b` were packed but not explicitly required by the order attributes. `x` was packed but earned 0 reward, indicating it was unneeded. No rules are confirmed for these items.*

#### Packing and Sealing Procedure
1. Pack **`c`** if `birthday` is true.  
2. Pack **`e`** if `gift_wrap` is true.  
3. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f for courier delivery]
4. Do not pack **`x`** (Brand sticker) unless additional rules are confirmed (not observed here).  
5. Seal the box only when all required items (per above) are included **exactly once**.

#### Unresolved Uncertainty
- **Items `a`, `b`, `d`, `y`**: No evidence from R13 confirms their inclusion or exclusion. Their presence in the box may depend on untested conditions (e.g., `first_order`, `member`, or other attributes not observed here).  
- **Item `d` (Tasting sample)**: Not mentioned in R13, so its rule is unknown.  
- **Item `y` (Coaster)**: No evidence of inclusion or exclusion in R13.  

#### Cited Evidence
- **R13**: Task failed despite including `f` (correct for `courier: true`) but missing `c` (required for `birthday: true`) and `e` (required for `gift_wrap: true`). This confirms the necessity of `c` and `e` in this context.

#### Constraints / Guardrails
- The inclusion of item `f` is now fully delegated to the [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f for courier delivery]
- Original constraints for `c` and `e` remain unchanged
- No direct logic for item `f` is retained in this skill
