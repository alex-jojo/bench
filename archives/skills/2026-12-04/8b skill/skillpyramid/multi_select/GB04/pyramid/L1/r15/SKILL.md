---
name: multi-select-gb04-r15
description: |
  Gift Packing Skill (Profile-06) with conditional item inclusion reuse
---

# Gift Packing Skill (Profile-06)

## Applicability Rules
- **a (Tea)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `first_order` is true | provides: Tea inclusion]
- **b (Cookies)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `member` is true | provides: Cookies inclusion]
- **c (Birthday card)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `birthday` is true | provides: Birthday card inclusion]
- **d (Tasting sample)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `gift_wrap` is true | provides: Tasting sample inclusion]
- **e (Decorative ribbon)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `gift_wrap` is true | provides: Decorative ribbon inclusion]
- **f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `courier` is true | provides: Extra cushioning pad inclusion]
- **x (Brand sticker)**: Required if `member` and `first_order` are both true.  
- **y (Coaster)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: `courier` is true | provides: Coaster inclusion]

## Packing & Sealing Procedure
1. Pack items based on the above rules, prioritizing required items in any order.  
2. Seal the box **only** when it contains exactly one unit of every required item and no others.  

## Unresolved Uncertainty
- **Item x (Brand sticker)**: The single example (R15) does not include it despite `member` and `first_order` being true. This could indicate an alternative condition (e.g., `gift_wrap` or `courier`) or a rule that applies to other profiles.  
- **Item y (Coaster)**: Not included in R15, but the rule assumes `courier` is true. This may reflect a profile-specific exception or an untested condition.  
- **Item f (Extra cushioning pad)**: Not included in R15, but the rule assumes `courier` is true. This may reflect a profile-specific exception or an untested condition.  

## Evidence
- **R15**: Sealed box contains `d`, `b`, and `a` under `member: true`, `first_order: true`, `gift_wrap: false`.  
- **Untested possibilities**: Rules for `x`, `y`, and `f` may depend on additional attributes or profile-specific overrides.
