---
name: multi-select-gb08-r17
description: |
  Gift Box Packing for Birthday with Gift Wrap
---

# Provisional Skill: Gift Box Packing for Birthday with Gift Wrap

## Purpose
Provides a reusable operation to pack essential items for birthday orders with gift wrap when courier delivery is true.

## When to Use
- When `courier` is true and `birthday` is true with `gift_wrap` true.
- When `courier` is true and no other specific conditions apply.

## Inputs / Expected Context
- Current order attributes including `birthday`, `gift_wrap`, and `courier` status.

## Workflow
1. **If** `courier` is true:  
   [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]  
2. **Else**:  
   Pack items `a`, `b`, and `e` if `birthday` is true and `gift_wrap` is true.  
3. **Seal** the box only after confirming it contains exactly one unit of each required item.  

## Verification
Check that the box contains exactly one unit of each required item with no extras.

## Constraints / Guardrails
- Only applicable when `courier` is true or when `birthday` and `gift_wrap` are true and `courier` is false.
- Does not handle other conditions like `member` or `first_order`.

## Output
A sealed box containing one unit each of required items (a, b, f for courier; a, b, e for birthday with gift wrap).
