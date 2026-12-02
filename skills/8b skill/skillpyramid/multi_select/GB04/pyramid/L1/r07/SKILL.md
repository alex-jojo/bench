---
name: multi-select-gb04-r07
description: |
  Gift Packing Skill with Conditional Logic Reuse
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true (handled by shared conditional logic).  
- **Other items**: Inclusion determined by `conditional-item-inclusion-based-on-attributes` skill.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes known | provides: conditional item inclusion]
2. Pack items from the conditional inclusion result.
3. Seal the box **only after** all required items are included.  

## Unresolved Uncertainty
- **c (Birthday card)**: Required only when `birthday` is true (confirmed by R07's failure). No evidence rules out additional conditions.  
- **Other items**: No conflicting examples exist to challenge conditional inclusion logic.  

## Verification
- Confirm conditional items (from shared skill) are included exactly when their conditions are met
- Ensure no items are included when conditions are false

## Constraints / Guardrails
- Depends on `conditional-item-inclusion-based-on-attributes` for core conditional logic
- Does not handle packing or sealing operations

## Output
- Gift box containing conditional items (based on attributes) and no always-required items
