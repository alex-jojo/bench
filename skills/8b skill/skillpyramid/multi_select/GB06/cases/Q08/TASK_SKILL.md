# Gift Box Packing for Birthday, First Order, and Gift Wrap  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack exactly one unit of each required shelf item for an order with `birthday` = true, `first_order` = true, and `gift_wrap` = true, then seal the box.  

## Possible Strategies  
1. **Identify required items** based on the following rules:  
   - **Item c (Birthday card):** Required because `birthday` is true (from `multi-select-gb06-r19`).  
   - **Item e (Decorative ribbon):** Required because `gift_wrap` is true (from `gift-wrap-decorative-ribbon`).  
   - **Item b (Cookies):** Required because `first_order` is true (from `multi-select-gb06-r08` and `multi-select-gb06-r20`).  
   - **Item f (Extra cushioning pad):** Required because `first_order` is true (from `multi-select-gb06-r08`).  
2. **Pack each required item** exactly once using `pack(item)`.  
3. **Seal the box** only after confirming all required items are included.  

## Retrieved Lessons  
- **`gift-wrap-decorative-ribbon`:** Item `e` is required if `gift_wrap` is true.  
- **`multi-select-gb06-r19`:** Item `c` is required if `birthday` is true.  
- **`multi-select-gb06-r08`:** Items `b` and `f` are required if `first_order` is true.  

## Execution Checklist  
1. **Check attributes:** Confirm `birthday`, `first_order`, and `gift_wrap` are all true.  
2. **Pack item c (Birthday card):** Call `pack("c")`.  
3. **Pack item e (Decorative ribbon):** Call `pack("e")` (via `gift-wrap-decorative-ribbon`).  
4. **Pack item b (Cookies):** Call `pack("b")` (for `first_order` = true).  
5. **Pack item f (Extra cushioning pad):** Call `pack("f")` (for `first_order` = true).  
6. **Seal the box:** Call `seal()` only after all required items are packed.  
7. **Verify:** Ensure the box contains exactly `c`, `e`, `b`, and `f` with no extras.  

## Cautions  
- **Unresolved uncertainty:** Item `a` (Tea) and `x` (Brand sticker) may have rules tied to `member` or other attributes not explicitly tested in this profile.  
- **Policy compliance:** Avoid adding items not required by the attributes (e.g., `d`, `y`).  
- **Sealing condition:** Do not call `seal()` until the box contains exactly one unit of each required item.  
Current observations and environment feedback always override this skill.