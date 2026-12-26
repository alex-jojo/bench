---
name: multi-select-gb01-r05
description: |
  Provisional Gift-Packing Skill with conditional item delegation
---

# Provisional Gift-Packing Skill

## Purpose
Provisional gift box assembly with explicit delegation of conditional item inclusion to a dedicated atomic skill.

## When to Use
Used during gift box packing for orders with uncertain inclusion rules, delegating known conditional items to `conditional-item-inclusion`.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`, `member`
- Shelf inventory for all items (a-f, x-y)
- Access to `conditional-item-inclusion` skill for core conditional logic

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: conditional item inclusion]
2. Pack **a** (Tea) if `first_order` is true (observed in R05).
3. Pack **b** (Cookies) as observed in this case (uncertain dependency).
4. Exclude **x** (Brand sticker) entirely (evidence rules it out in R05).
5. Do not pack **d** (Tasting sample) or **y** (Coaster) unless new evidence emerges.

## Verification
- Confirm `conditional-item-inclusion` provides correct c/e/f based on attributes
- Verify **a** is present if `first_order` is true
- Confirm **b** is included as observed
- Ensure **x** is excluded
- Validate no **d** or **y** are present

## Constraints / Guardrails
- Only delegates known conditional items (c, e, f) to `conditional-item-inclusion`
- Maintains uncertainty around **a** and **b** inclusions
- Explicitly excludes **x** based on R05 evidence
- Does not handle **d** or **y** unless new evidence emerges

## Output
A gift box containing:
- Conditional items (c, e, f) via `conditional-item-inclusion`
- **a** if `first_order` is true
- **b** as observed
- No **x**, **d**, or **y** unless new evidence changes this
