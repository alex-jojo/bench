---
name: multi-select-gb12-r13
description: |
  Provisional Gift-Packing Skill (Instance: profile-09) with birthday check delegation
---

# Provisional Gift-Packing Skill (Instance: profile-09)

## Purpose  
Pack gift items based on observed patterns from a single successful example, with delegated birthday card inclusion logic.

## When to Use  
When processing an order with known `birthday` and `gift_wrap` attributes, and following the item inclusion patterns observed in trajectory R13.

## Inputs / Expected Context  
- Order slip with `birthday` and `gift_wrap` attributes  
- Shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon)  
- Access to the [reuse skill: check-birthday-include-c | when: birthday is true | provides: include item c in the box]

## Workflow  
1. [reuse skill: check-birthday-include-c | when: birthday is true | provides: include item c in the box]  
2. Pack **e (Decorative ribbon)** if `gift_wrap` is true.  
3. Pack **a (Tea)** and **b (Cookies)** (observed in R13, but no rule confirmed).  
4. Seal the box when all required items are included.  

## Verification  
- Confirm that item **c** is present in the box **only when** `birthday` is true (via reused skill logic)  
- Ensure **e** is packed when `gift_wrap` is true  
- Confirm **a** and **b** are included as observed in R13  

## Constraints / Guardrails  
- This skill applies **only** to the item inclusion patterns observed in trajectory R13  
- Does not handle other items or attributes (e.g., `courier`, `member`)  
- Must not be used in isolation to determine full packing rules  

## Output  
- A gift box containing:  
  - **c** (Birthday card) if `birthday: true`  
  - **e** (Decorative ribbon) if `gift_wrap: true`  
  - **a** (Tea) and **b** (Cookies) as observed in R13  
- Sealed when all required items are included
