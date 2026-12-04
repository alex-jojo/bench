# Gift Box Conditional Pack (Profile R19)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift Box Packing with Conditional Item Inclusion based on order attributes: birthday (true), member (true), courier (true).  

## Possible Strategies  
1. Parse order attributes: birthday=true, member=true, courier=true, first_order=false, gift_wrap=false.  
2. Evaluate shelf items against the store's fixed policy:  
   - Include **a (Tea)** if `member` is true (retrieved from multi-select-gb03-r13, r17).  
   - Include **b (Cookies)** as a base item (retrieved from multi-select-gb03-r16, r17).  
   - Include **c (Birthday card)** if `birthday` is true (retrieved from multi-select-gb03-r13, r17).  
   - Include **f (Extra cushioning pad)** if `courier` is true (retrieved from multi-select-gb03-r17).  
   - Exclude **d (Tasting sample)**, **x (Brand sticker)**, **y (Coaster)**, and **e (Decorative ribbon)** (gift_wrap is false, first_order is false).  
3. Seal the box when all required items are present and no extras are included.  

## Retrieved Lessons  
- **multi-select-gb03-r13**: Conditional inclusion of `c` (Birthday card) when `birthday` is true.  
- **multi-select-gb03-r17**: Base inclusion of `a` (Tea) and `b` (Cookies), plus `f` (Extra cushioning pad) for `courier=true`.  
- **multi-select-gb03-r16**: Base items `a`, `b`, `d` are conditionally applied, but `d` is excluded here due to `first_order=false`.  

## Execution Checklist  
1. Confirm order attributes: `birthday=true`, `member=true`, `courier=true`.  
2. Pack **a (Tea)** once (required by `member=true`).  
3. Pack **b (Cookies)** once (base item).  
4. Pack **c (Birthday card)** once (required by `birthday=true`).  
5. Pack **f (Extra cushioning pad)** once (required by `courier=true`).  
6. Avoid packing **d**, **e**, **x**, **y** (not required by current attributes).  
7. Call `seal()` only when the box contains exactly one unit of **a**, **b**, **c**, **f** and no other items.  

## Cautions  
- Do not include items not explicitly required by the current attribute combination (e.g., `d`, `e`, `x`, `y`).  
- Courier delivery (`courier=true`) may require padding (`f`), but gift wrap (`gift_wrap`) is not active here.  
- Membership (`member=true`) unlocks `a` (Tea), but not other items unless explicitly required.  
- Double-check that no extra copies of required items are added.  

Current observations and environment feedback always override this skill.