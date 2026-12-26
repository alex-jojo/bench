---
name: multi-select-gb04-r01
description: |
  Provisional Skill for Gift Box Packing with Reused Birthday Card Logic
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box according to order attributes while delegating birthday card inclusion to a shared atomic skill.

## When to Use
This skill is used when processing gift box packing tasks with known order attributes (birthday, first_order, member, gift_wrap, courier).

## Inputs / Expected Context
- Order attributes including `birthday`, `first_order`, `member`, `gift_wrap`, and `courier`
- Shelf inventory availability for items a-f, x, y
- Access to the `pack()` and `seal()` tools

## Workflow
1. **Check order attributes** (`birthday`, `first_order`, `member`, `gift_wrap`, `courier`).  
2. **Pack required items**:  
   [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: includes item c (Birthday card) if applicable]  
   - Do not include items not explicitly tied to the order attributes (e.g., `y`, `f`, `d`, `a` in R01).  
3. **Seal the box** only when all required items are included and no unneeded items are present.

## Verification
- Confirm that the gift box contains exactly one unit of item `c` when `birthday` is true  
- Confirm that the gift box contains no units of item `c` when `birthday` is false  
- Ensure no unneeded items (e.g., `y`, `f`, `d`, `a`) are included  

## Constraints / Guardrails
- Only applicable when `birthday` is explicitly true or false  
- Does not handle other item inclusion rules beyond the delegated birthday card logic  
- Does not modify or check other order attributes beyond what's needed for item inclusion  

## Output
- A gift box containing item `c` (Birthday card) if `birthday` is true  
- A gift box without item `c` if `birthday` is false  
- No unneeded items included based on observed task failures
