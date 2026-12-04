---
name: multi-select-gb12-r03
description: |
  Gift Packing Skill (Instance: profile-20) with birthday card inclusion via reuse
---

# Gift Packing Skill (Instance: profile-20)

## Purpose  
Pack items based on `first_order` and `courier` attributes, with conditional inclusion of item `c` (Birthday card) via reuse of shared logic.

## When to Use  
When processing an order with known `first_order`, `courier`, and `birthday` attributes.

## Inputs / Expected Context  
- Order slip with `first_order`, `courier`, and `birthday` attributes.  
- Shelf items a (Tea), b (Cookies), d (Tasting sample), f (Extra cushioning pad), and c (Birthday card).  

## Workflow  
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `first_order` is **true**.  
2. Pack **f (Extra cushioning pad)** if `courier` is **true**.  
3. [reuse skill: check-birthday-include-c | when: `birthday` is true | provides: add item `c` (Birthday card) if needed]  
4. Seal the box **only** when it contains exactly one unit of each required item and no others.  

## Verification  
- Confirm that items **a**, **b**, **d**, and **f** are present per their conditions.  
- Confirm item **c** is present **only when** `birthday` is true (verified via reused skill).  
- Ensure no extra steps or items are added beyond required conditions.  

## Constraints / Guardrails  
- This skill applies **only** to the `first_order`, `courier`, and `birthday` attributes.  
- Does not handle other items or attributes (e.g., `gift_wrap`, `member`).  
- Must not be used in isolation to determine full packing rules.  

## Output  
- A box containing:  
  - **a, b, d** if `first_order: true`  
  - **f** if `courier: true`  
  - **c** if `birthday: true`  
- No extraneous items (e.g., **e**).
