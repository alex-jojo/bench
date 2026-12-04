---
name: multi-select-gb12-r18
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Delegation
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box based on observed conditions, delegating birthday-specific logic to a shared skill for item `c` (Birthday card).

## When to Use
When processing an order with attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=true, or similar conditions requiring conditional item inclusion.

## Inputs / Expected Context
- Order slip with attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).
- Shelf items `a` (Tea), `b` (Cookies), `d` (Tasting sample), `f` (Extra cushioning pad) pre-verified for inclusion.
- Access to shelf item `c` (Birthday card) and the `check-birthday-include-c` skill.

## Workflow
1. Pack items `a` (Tea), `b` (Cookies), `d` (Tasting sample), and `f` (Extra cushioning pad) once each using `pack(item)`.
2. [reuse skill: check-birthday-include-c | when: birthday=true | provides: conditional inclusion of item `c`]
3. Seal the box with `seal()` when all required items are included and no extras.

## Verification
- Confirm item `c` is present **only when** `birthday` is true (via reuse skill).
- Ensure items `a`, `b`, `d`, and `f` are always included under current conditions.
- Validate no unneeded items are packed.

## Constraints / Guardrails
- Only applies to observed conditions (`birthday=true`, `courier=true`, etc.).
- Does not handle `gift_wrap` or `member` logic (see unresolved uncertainties).
- Must not be used in isolation for full packing rules.

## Output
- A gift box containing items `a`, `b`, `d`, `f`, and optionally `c` (if `birthday=true`).
- Sealed box with no extra items.
