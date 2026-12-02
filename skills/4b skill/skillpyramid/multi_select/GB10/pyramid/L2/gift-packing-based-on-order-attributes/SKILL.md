---
name: gift-packing-based-on-order-attributes
description: |
  High-level framework for determining required items based on customer order attributes
---

# Gift Packing Based on Order Attributes  

## Purpose  
Provides a procedural schema for determining which items to pack based on customer order attributes like birthday, first_order, gift_wrap, courier, and member.  

## When to Use  
When packing a gift box and determining which items to include based on customer order attributes.  

## Inputs / Expected Context  
- Order attributes: birthday (boolean), first_order (boolean), gift_wrap (boolean), courier (boolean), member (boolean)  
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)  

## Workflow  
1. **Evaluate order attributes** to determine required items:  
   - **Always required**: a (Tea), b (Cookies)  
   - **Conditional requirements**:  
     - c (Birthday card) if birthday is true  
     - e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap is true  
     - d (Tasting sample) if courier is true  
     - x (Brand sticker) if member is true  
     - y (Coaster) if first_order is true  
2. **Pack exactly one unit of each required item** based on attribute conditions.  
3. **Seal the box** only when it contains exactly one unit of each required item and no others.  

## Verification  
- Confirm that the sealed box contains exactly one unit of each required item.  
- Ensure no extra items are included.  
- Verify that all required items are present based on attribute conditions.  

## Constraints / Guardrails  
- Items are required based on at most two attributes.  
- Always pack a and b.  
- Avoid packing items not explicitly required by attribute conditions.  
- Only seal when all required items are present.  

## Output  
A sealed gift box containing exactly one unit of each required item based on the order attributes.
