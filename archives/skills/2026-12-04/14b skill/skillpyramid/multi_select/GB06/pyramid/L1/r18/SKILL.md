---
name: multi-select-gb06-r18
description: |
  Gift Box Packing Skill (Revised with Conditional Logic)
---

# Gift Box Packing Skill (Revised with Conditional Logic)

## Purpose
Pack a gift box using conditional inclusion rules based on order attributes, delegating to a shared atomic rule for item selection.

## When to Use
When executing gift box packing tasks with known order attributes (e.g., `birthday`, `gift_wrap`, `first_order`, `courier`).

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)
- Access to the `conditional-item-inclusion` skill

## Workflow
1. **Evaluate Conditional Inclusion**: Call `[reuse skill: conditional-item-inclusion | when: order attributes available | provides: list of required items]` to determine which items to pack based on current order attributes.
2. **Pack Required Items**: Use `pack(item)` for each item ID returned by the conditional inclusion logic.
3. **Seal the Box**: Call `seal()` once all required items are packed, ensuring no extra items are included.

## Verification
- Confirm that the conditional-item-inclusion skill returns the correct item list for the current order attributes.
- Ensure the box contains exactly the items returned by the conditional logic, with no additions or omissions.

## Constraints / Guardrails
- Do not manually override the conditional-item-inclusion logic without explicit validation.
- If the conditional logic returns conflicting or incomplete results, escalate for rule review.
- Avoid packing items not explicitly included by the conditional logic.

## Output
A sealed gift box containing exactly the items determined by the `conditional-item-inclusion` skill for the current order attributes.
