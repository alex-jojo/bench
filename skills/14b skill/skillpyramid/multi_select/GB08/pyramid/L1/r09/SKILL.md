---
name: multi-select-gb08-r09
description: |
  Provisional Skill for Gift Box Packing with Courier Cushioning Reuse
---

# Provisional Skill for Gift Box Packing with Courier Cushioning Reuse

## Purpose
Pack gift boxes according to observed rules while reusing the standardized courier cushioning logic.

## When to Use
Triggered by gift box packing tasks with known order attributes (birthday, gift_wrap, courier, etc.)

## Inputs / Expected Context
- Order slip with attributes: birthday, gift_wrap, courier, member, first_order
- Shelf access to items a-f, x-y
- Observation of current box contents and remaining tool calls

## Workflow
1. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
2. Pack `c` (Birthday card) if `birthday` is true.  
3. Avoid including `d` (Tasting sample) when `gift_wrap` is true.  
4. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier is true | provides: pack item f if needed]  
5. Seal the box only when all required items are present and no unneeded items are included.  

## Verification
- Confirm the box contains exactly one unit of item f when courier: true  
- Ensure `e` is present when `gift_wrap` is true  
- Ensure `c` is present when `birthday` is true  
- Ensure `d` is excluded when `gift_wrap` is true  
- Confirm no extra units of unneeded items are included  

## Constraints / Guardrails
- Only applies to gift box packing scenarios  
- Does not consider other attributes like `first_order` or `member` for item inclusion unless explicitly observed  
- Courier cushioning logic is strictly delegated to the reused skill  

## Output
A gift box containing:
- `e` (Decorative ribbon) when `gift_wrap` is true
- `c` (Birthday card) when `birthday` is true
- `f` (Extra cushioning pad) when `courier` is true
- No `d` (Tasting sample) when `gift_wrap` is true
- Exactly one unit of each required item, no duplicates
