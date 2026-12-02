---
name: gift-wrap-decorative-ribbon
description: |
  Determines inclusion of decorative ribbon (e) based on gift_wrap attribute
---

# Gift Wrapping Rule for Decorative Ribbon (e)

## Purpose
Checks if `gift_wrap` is true to determine inclusion of decorative ribbon (item e).

## When to Use
- When evaluating whether to pack item e (Decorative ribbon)
- When `gift_wrap` attribute is present in the order

## Inputs / Expected Context
- `gift_wrap` boolean attribute from the order slip

## Workflow
[reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: pack item e]
1. If `gift_wrap` is true, pack item `e` (Decorative ribbon)
2. If `gift_wrap` is false, do not pack item `e`

## Verification
- Confirm item `e` is only included when `gift_wrap` is true
- Ensure no extra units of `e` are packed

## Constraints / Guardrails
- Only applies to item `e` (Decorative ribbon)
- Depends solely on `gift_wrap` attribute
- No other attributes influence this rule

## Output
- Item `e` included in the box if and only if `gift_wrap` is true
