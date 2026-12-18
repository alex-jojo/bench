---
name: conditional-include-e-f
description: |
  Adds e (Decorative ribbon) for gift_wrap=true and f (Extra cushioning pad) for courier=true
---

# Conditional Item Inclusion for Gift Wrap and Courier

## Purpose
Adds e (Decorative ribbon) for gift_wrap=true and f (Extra cushioning pad) for courier=true

## When to Use
- When gift_wrap attribute is true
- When courier attribute is true

## Inputs / Expected Context
- gift_wrap (boolean)
- courier (boolean)

## Workflow
1. If gift_wrap is true, pack item e (Decorative ribbon)
2. If courier is true, pack item f (Extra cushioning pad)
3. Do not pack other items

## Verification
- Confirm e is present when gift_wrap is true
- Confirm f is present when courier is true
- Ensure no other items are included

## Constraints / Guardrails
- Only handles e and f inclusion
- Does not override other item rules
- Requires explicit attribute checks

## Output
- Box contains e if gift_wrap is true
- Box contains f if courier is true
- No other items included
