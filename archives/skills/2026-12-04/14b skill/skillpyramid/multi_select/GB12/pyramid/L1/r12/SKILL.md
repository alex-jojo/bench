---
name: multi-select-gb12-r12
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Integration
---

# Provisional Skill for Gift Box Packing with Birthday Card Integration

## Purpose
Pack gift box items based on `first_order`, `gift_wrap`, and `birthday` attributes, delegating birthday-specific logic to a shared skill.

## When to Use
When processing gift box orders with observed conditions from R12, including potential `birthday` attribute checks.

## Inputs / Expected Context
- Order slip with `first_order`, `gift_wrap`, and `birthday` attributes.
- Shelf items a (Tea), b (Cookies), e (Decorative ribbon), and c (Birthday card).

## Workflow
1. Pack **a** (Tea) and **b** (Cookies) when `first_order` is true.  
2. Pack **e** (Decorative ribbon) when `gift_wrap` is true.  
3. [reuse skill: check-birthday-include-c | when: `birthday: true` | provides: "Adds item c (Birthday card) to box"]  
4. Seal the box only after all required items are included **once** (no duplicates).  

## Verification
- Confirm that item **c** is present in the box **only when** `birthday` is true.  
- Ensure items **a**, **b**, and **e** are included according to their respective conditions.  
- Validate sealing occurs only after all required items are packed.  

## Constraints / Guardrails
- This skill applies **only** to the observed conditions in R12.  
- Does not handle attributes like `courier` or items like `d`, `f`, `x`, `y` without evidence.  
- Must not be used in isolation to determine full packing rules.  

## Output
- A gift box containing items **a**, **b**, **e**, and **c** (if applicable) packed once each, sealed when complete.  
- Task success depends on meeting all item requirements and proper sealing.
