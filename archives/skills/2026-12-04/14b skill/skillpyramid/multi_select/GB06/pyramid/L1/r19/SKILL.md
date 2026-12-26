---
name: multi-select-gb06-r19
description: |
  Skill: Gift Box Packing Policy (Profile-03) with conditional logic
---

# Gift Box Packing Policy (Profile-03)

## Purpose
Pack gift boxes for orders with birthday-specific requirements using conditional item inclusion rules.

## When to Use
When processing orders where `birthday` is true, and gift wrapping is not required (`gift_wrap` is false).

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. **Evaluate Conditional Inclusion**:
   [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules]
2. **Pack Required Items**:
   - Include items identified by the conditional-item-inclusion skill.
   - Ensure exactly one unit of each required item is present.
3. **Seal the Box**:
   - Confirm no unneeded items (e.g., `d`, `f`, `x`, `y`) are included.
   - Seal only when all required items are present.

## Verification
- Confirm items are included based on `birthday` and other attributes as defined by the conditional-item-inclusion skill.
- Ensure no unneeded items are present in the final box.

## Constraints / Guardrails
- This skill relies on the `conditional-item-inclusion` skill for item selection.
- Excludes items not specified by the conditional rules (e.g., `d`, `f`, `x`, `y`).
- Does not handle complex attribute combinations beyond what is defined in the conditional logic.

## Output
A sealed gift box containing exactly one unit of each required item based on the order's attributes.
