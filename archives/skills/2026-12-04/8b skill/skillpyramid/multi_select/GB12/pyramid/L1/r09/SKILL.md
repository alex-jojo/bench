---
name: multi-select-gb12-r09
description: |
  Gift Box Packing Rules with Conditional Item Inclusion
---

# Gift Box Packing Rules with Conditional Item Inclusion  
**Applicability:**  
- **a (Tea):** Always required.  
- **b (Cookies):** Always required.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **c (Birthday card), d (Tasting sample), e (Decorative ribbon), x (Brand sticker):** Determined by shared conditional logic.  

**Procedure:**  
1. Pack **a** and **b** first (always required).  
2. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: member, first_order, birthday, or gift_wrap is true | provides: required items based on attributes]  
3. If `courier` is true, pack **f**.  
4. Seal only after confirming all required items are included.  

**Unresolved Uncertainty:**  
- **y (Coaster):** Not rewarded in this case, but its inclusion in the box (without reward) suggests it may be unneeded. However, this single example cannot confirm a "never" rule. Further testing is required.  

**Cited Evidence:**  
- **R09:** `courier` is true, and **f** was packed (rewarded).  
- **R09:** `gift_wrap` is false, so **d** and **e** were not included.  
- **R09:** `birthday`, `member`, and `first_order` are false, so **c**, **x** were not included.  

**Note:** This skill delegates conditional item logic to the shared skill while retaining unique rules for **a**, **b**, and **f**.

# Conditional Item Inclusion Based on Order Attributes

## Purpose
Determines which items must be included in a gift box based on order-specific attributes.

## When to Use
- When packing a gift box with `gift_wrap`, `member`, `first_order`, or `birthday` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if courier delivery is requested.

## Workflow
1. **Always pack** **a (Tea)** and **b (Cookies)**.  
2. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: member, first_order, birthday, or gift_wrap is true | provides: required items based on attributes]  
3. **If `courier` is true**, pack **f (Extra cushioning pad)**.  
4. Confirm all required items from step 2 and step 3 are included before sealing.  

## Verification
- Confirm the box contains exactly the items specified by the shared skill's logic (c, d, e, x) and any courier-specific item **f**. No extras, no omissions.  

## Constraints / Guardrails
- This skill only handles item inclusion based on the listed attributes. Other conditions (e.g., `courier`) are managed by higher-level skills.  
- Items not covered by these rules (e.g., **y**) should not be included unless explicitly required by other logic.  

## Output
- A list of items required based on the active order attributes, including **a**, **b**, and any courier-specific **f**.
