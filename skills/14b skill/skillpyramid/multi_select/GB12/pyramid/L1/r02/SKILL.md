---
name: multi-select-gb12-r02
description: |
  Gift Packing Skill with Birthday Card Integration via Shared Logic
---

# Gift Packing Skill with Birthday Card Integration via Shared Logic

## Purpose
Pack gift items based on order attributes, delegating birthday-specific logic to a shared skill for conditional inclusion of the Birthday card (item c).

## When to Use
When processing orders with attributes like `gift_wrap`, `first_order`, `member`, or `birthday` that influence item selection.

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`.
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster).

## Workflow
1. [reuse skill: check-birthday-include-c | when: birthday=true | provides: pack item c]
2. If `gift_wrap` is true, pack items `d` (Tasting sample) and `e` (Decorative ribbon).
3. If `first_order` or `member` is true, pack items `a` (Tea) and `b` (Cookies).
4. Seal the box after adding exactly one unit of each required item.

## Verification
- Confirm item `c` is present only when `birthday` is true (via shared skill logic).
- Ensure items `d` and `e` are included only when `gift_wrap` is true.
- Verify items `a` and `b` are included when `first_order` or `member` is true.
- Ensure no extra items are added unless explicitly required by attributes.

## Constraints / Guardrails
- Does not handle items `f`, `x`, or `y` (no evidence for inclusion rules).
- Relies on shared skill `check-birthday-include-c` for birthday logic; this skill focuses on other attribute-driven item selections.
- Relying on a single example (R02) for item inclusion logic; may require refinement with more data.

## Output
- A gift box containing exactly one unit of each required item based on order attributes.
- No changes to the box if attributes do not trigger item inclusion.
