# Conditional Gift Box Packing for First Order  
  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  
  
## Purpose  
Pack exactly one unit of each required shelf item for a first-time order (first_order = true) and seal the box based on order attributes.  
  
## Possible Strategies  
1. **Evaluate order attributes**: Confirm `first_order` is true and other attributes (`birthday`, `gift_wrap`, `courier`, `member`) are false.  
2. **Identify required items**:  
   - **a (Tea)**: Required if `courier` or `first_order` is true (per multi-select-gb05-r02 and multi-select-gb05-r14).  
   - **b (Cookies)**: Required if `first_order` is true (per multi-select-gb05-r02 and multi-select-gb05-r14).  
   - **Other items**: Exclude items tied to false attributes (e.g., `d` for `member`, `e` for `courier`, `x` for `member`).  
3. **Pack items**: Use `pack(a)` and `pack(b)` to add one unit of each required item.  
4. **Seal the box**: Call `seal()` only when the box contains exactly `a` and `b` with no extras.  
  
## Retrieved Lessons  
- **conditional-item-packing-based-on-order-attributes**: Items are tied to at most two attributes; only pack if conditions are explicitly met.  
- **multi-select-gb05-r14**: For `first_order` = true, `a` and `b` are required. Other items like `d` (Tasting sample) or `x` (Brand sticker) are excluded when their dependent attributes are false.  
- **multi-select-gb05-r02**: `b` (Cookies) is required for `first_order` = true, while `a` (Tea) depends on `courier` or `first_order`.  
  
## Execution Checklist  
- **Confirm attributes**: Verify `first_order` is true and other attributes are false.  
- **Pack required items**:  
  - Call `pack(a)` to add Tea.  
  - Call `pack(b)` to add Cookies.  
- **Avoid extras**: Do not include items like `c` (Birthday card), `d`, `e`, `f`, `x`, or `y` unless their conditions are explicitly met.  
- **Seal the box**: Call `seal()` only after confirming the box contains exactly `a` and `b` with no additional items.  
  
## Cautions  
- **Do not add unneeded items**: Items like `c` (Birthday card) or `x` (Brand sticker) are excluded when their dependent attributes (e.g., `birthday`, `member`) are false.  
- **Avoid duplicates**: Each `pack()` call adds one unit, but only one unit of each required item is needed.  
- **Reserve seal call**: Ensure sealing occurs only after confirming exact item requirements to avoid failed outcomes.  
  
Current observations and environment feedback always override this skill.