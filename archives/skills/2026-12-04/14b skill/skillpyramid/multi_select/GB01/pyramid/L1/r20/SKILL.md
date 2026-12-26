---
name: multi-select-gb01-r20
description: |
  Profile-specific gift-packing rule for first-order courier deliveries
---

# Multi-Select Gift Box Packing (First-Order Courier Profile)

## Purpose
Pack tea (a), cookies (b), and delegate core attribute-based items (c, e, f) for first-order courier deliveries.

## When to Use
Used when:
- `first_order` is true
- `courier` is true
- No other order attributes (birthday, gift_wrap) are explicitly required

## Inputs / Expected Context
- Order slip with `first_order`: true, `courier`: true
- Access to shelf items a, b, c, e, f
- Delegation to [reuse skill: core-packing-rules | when: order attributes | provides: core items c, e, f]

## Workflow
1. [reuse skill: core-packing-rules | when: order attributes | provides: core items c, e, f]
2. Pack **a (Tea)** and **b (Cookies)** when `first_order`: true and `courier`: true
3. Seal the box after adding all required items

## Verification
- Confirm core rules applied: item c if birthday=true, e if gift_wrap=true, f if courier=true
- Confirm presence of items a and b when `first_order`: true and `courier`: true
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Only applies to first-order courier deliveries
- Requires explicit `first_order`: true and `courier`: true
- Does not handle gift_wrap or birthday attributes directly
- Must be used with core-packing-rules for full attribute coverage

## Output
Gift box containing:
- 1 unit each of a (Tea) and b (Cookies)
- 1 unit each of c, e, f (when applicable via core rules)
