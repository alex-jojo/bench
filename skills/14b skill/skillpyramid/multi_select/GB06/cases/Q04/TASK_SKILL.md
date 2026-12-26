# First-Order Gift Box Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack gift boxes for first-time customers by including exactly Tea (a), Cookies (b), and Tasting Sample (d) based on the first_order attribute.  

## Possible Strategies  
1. Confirm the order's first_order attribute is explicitly true.  
2. Use the conditional-first-order-items skill to include items a, b, and d.  
3. Seal the box after verifying no extraneous items are present.  

## Retrieved Lessons  
- **conditional-first-order-items**: Specifies that items a (Tea), b (Cookies), and d (Tasting Sample) must be included when first_order is true.  
- **multi-select-gb06-r13**: Confirms that profile-based packing policies require strict adherence to item inclusion rules without assumptions about other attributes (e.g., gift_wrap or courier).  

## Execution Checklist  
1. **Verify first_order status**: Confirm the order's first_order attribute is true (as in the current observation).  
2. **Pack required items**: Use `pack("a")`, `pack("b")`, and `pack("d")` to include Tea, Cookies, and Tasting Sample.  
3. **Avoid extraneous items**: Do not include items like c (Birthday card), e (Decorative ribbon), or others unless explicitly required by other attributes (not applicable here).  
4. **Seal the box**: Call `seal()` only when the box contains exactly one unit each of a, b, and d, and no other items.  

## Cautions  
- Do not assume other attributes (birthday, gift_wrap, courier) affect item selection unless explicitly confirmed.  
- Verify first_order is true before including conditional items.  
- Avoid adding items not explicitly required by the profile (e.g., no Brand stickers or cushioning pads unless courier is true).  

Current observations and environment feedback always override this skill.