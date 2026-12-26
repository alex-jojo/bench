# Gift Box Policy for Birthday, First-Order, and Gift Wrap  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional gift box packing with first-order item inclusion, birthday card addition, and gift wrap ribbon inclusion.  

## Possible Strategies  
1. Use `conditional-first-order-items` to include Tea (a), Cookies (b), and Tasting Sample (d) when `first_order: true`.  
2. Add Birthday card (c) explicitly when `birthday: true`.  
3. Include Decorative ribbon (e) when `gift_wrap: true`.  
4. Seal only when all required items are present with no extras.  

## Retrieved Lessons  
- **conditional-first-order-items**: Includes Tea (a), Cookies (b), and Tasting Sample (d) when `first_order: true`.  
- **multi-select-gb06-r13**: Confirms conditional first-order item reuse logic.  
- **multi-select-gb06-r16**: Integrates birthday and gift_wrap checks for card (c) and ribbon (e).  

## Execution Checklist  
1. **Confirm order attributes**: Verify `birthday: true`, `first_order: true`, and `gift_wrap: true` from the order slip.  
2. **Pack first-order items**:  
   - Use `pack("a")`, `pack("b")`, and `pack("d")` via `conditional-first-order-items` skill.  
3. **Add birthday card**:  
   - Use `pack("c")` explicitly if `birthday: true`.  
4. **Include gift wrap ribbon**:  
   - Use `pack("e")` if `gift_wrap: true`.  
5. **Verify exclusivity**: Ensure no other items (e.g., f, x, y) are added unless explicitly required.  
6. **Seal the box**: Call `seal()` only when the box contains exactly one unit each of a, b, d, c, and e.  

## Cautions  
- Do not assume item requirements based on attribute names (e.g., "Birthday card" for `birthday: true` must be explicitly confirmed).  
- Strictly follow policy rules: `first_order: true` triggers a, b, d; `gift_wrap: true` triggers e; `birthday: true` triggers c.  
- Avoid adding unrequired items like f (cushioning pad) or x (brand sticker) unless explicitly mandated by other rules.  

Current observations and environment feedback always override this skill.