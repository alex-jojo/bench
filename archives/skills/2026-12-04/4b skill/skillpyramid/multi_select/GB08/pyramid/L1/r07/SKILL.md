---
name: multi-select-gb08-r07
description: |
  Gift Packing for First-Time Orders with Courier Reuse
---

# Gift Packing for First-Time Orders

## Purpose
Packs essential items for first-time orders, incorporating courier-specific packing when applicable.

## When to Use
- When `first_order` is true
- When `courier` is true (reuses courier packing procedure)

## Inputs / Expected Context
- Order attributes: `first_order`, `birthday`, `courier`

## Workflow
1. Pack items `a` (Tea), `b` (Cookies), `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) if `first_order` is true.
2. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]
3. Pack `c` (Birthday card) only if `birthday` is true.
4. Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of each required item.
- Ensure no extra items are included beyond the required ones.

## Constraints / Guardrails
- Only applies when `first_order` is true.
- Courier packing (step 2) is optional and depends on delivery method.
- `c` (Birthday card) is only included if `birthday` is true.

## Output
A sealed box containing one unit each of required items (a, b, d, x, y) plus courier-specific items (a, b, f) if applicable, and `c` if `birthday` is true.
