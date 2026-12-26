---
name: multi-select-gb10-r19
description: |
  Skill: Gift Box Packing Policy (Based on R19) with conditional inclusion
---

# Gift Box Packing Policy (Based on R19)

## Purpose
Pack a gift box according to order attributes, ensuring required items are included based on conditional rules.

## When to Use
When processing an order with attributes like birthday, courier, or gift_wrap, this skill delegates item inclusion logic to the conditional-item-inclusion policy.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item from the output of the conditional-item-inclusion skill (e.g., item c if birthday is true, item f if courier is true)
3. Seal the box only when all required items are present per the conditional-item-inclusion policy

## Verification
- Confirm the box contains exactly one unit of each item specified by the conditional-item-inclusion skill for the current order attributes
- Ensure no unneeded items (like d, e, x, y) are present

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Avoid assuming additional rules beyond those defined in the shared conditional-item-inclusion skill

## Output
A correctly packed gift box with items determined by the conditional-item-inclusion policy, ready for sealing.
