# Gift-Box Packing Policy Adapter  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a gift box containing exactly one unit of every required item based on the current order attributes (birthday, courier, first_order, gift_wrap, member) using the store's fixed packing policy.  

## Possible Strategies  
1. Evaluate each shelf item against the five order attributes to determine inclusion.  
2. Use retrieved lessons to identify required items:  
   - Include `f` (Extra cushioning pad) when `courier` is true.  
   - Include `c` (Birthday card) when `birthday` is true.  
   - Include `e` (Decorative ribbon) when `gift_wrap` is true.  
   - Include `a` (Tea) and `b` (Cookies) when `first_order` and `member` are both true.  
3. Exclude items not explicitly required by the policy (e.g., `d` when `gift_wrap` is true).  

## Retrieved Lessons  
- **multi-select-gb08-r09**: Extra cushioning pad (`f`) is required for courier delivery.  
- **multi-select-gb08-r11**: Birthday card (`c`) is required for birthday orders.  
- **multi-select-gb08-r19**: Decorative ribbon (`e`) is required for gift wrap.  
- **multi-select-gb08-r20**: Tea (`a`) and Cookies (`b`) are required for first-time members.  

## Execution Checklist  
1. **Pack `a` (Tea)** if `first_order` and `member` are both true.  
2. **Pack `b` (Cookies)** if `first_order` and `member` are both true.  
3. **Pack `c` (Birthday card)** if `birthday` is true.  
4. **Pack `e` (Decorative ribbon)** if `gift_wrap` is true.  
5. **Pack `f` (Extra cushioning pad)** if `courier` is true.  
6. **Exclude `d` (Tasting sample)** when `gift_wrap` is true.  
7. **Seal the box** only when all required items are present (exactly one unit each) and no unneeded items are included.  

## Cautions  
- Do not assume item requirements based on name similarity (e.g., "Birthday card" ≠ `birthday` attribute alone).  
- Strictly follow policy rules for inclusion/exclusion; historical failures show penalties for extras.  
- Verify all conditions (e.g., `first_order` and `member` must both be true for `a`/`b`).  

Current observations and environment feedback always override this skill.