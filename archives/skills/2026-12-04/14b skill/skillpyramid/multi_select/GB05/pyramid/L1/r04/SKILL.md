---
name: multi-select-gb05-r04
description: |
  Provisional Skill for Gift Box Packing (Profile-17) with conditional item delegation
---

# Provisional Skill for Gift Box Packing (Profile-17)

## Purpose
Pack gift boxes for Profile-17 using standardized conditional logic for standard items and unresolved profile-specific items.

## When to Use
During gift box packing for Profile-17 when order attributes require conditional inclusion of standard items.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: standard item inclusion rules]
2. Pack items returned by the conditional-gift-item-inclusion skill (c, e, or f)
3. Pack **a (Tea)** and **b (Cookies)** as observed in R04 (dependency on attributes remains unresolved)
4. Seal the box after all required items are added

## Verification
- Confirm standard items (c, e, f) are included per conditional-gift-item-inclusion rules
- Confirm items **a** and **b** are included per original R04 observations

## Constraints / Guardrails
- Items **a** and **b** are included based on unresolved rules from R04
- Task success in R04 required **a, b, c, e**
- No reward for sealing (step 4), but task success was achieved in R04

## Output
A gift box containing:
- Standard items (c, e, or f) per conditional rules
- Profile-specific items **a** and **b** as observed in R04
