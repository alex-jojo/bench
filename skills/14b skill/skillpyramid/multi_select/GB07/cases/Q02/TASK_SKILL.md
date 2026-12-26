# Conditional Gift Box Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box with exactly one unit of each required item based on order attributes (birthday, first_order, etc.)  

## Possible Strategies  
1. Evaluate order attributes (birthday=true, first_order=true in this case)  
2. Apply conditional rules to determine required items:  
   - Item **a (Tea)** and **b (Cookies)** are required when `first_order` is true (per multi-select-gb07-r03/r09).  
   - Item **c (Birthday card)** is required when `birthday` is true (per conditional-item-pack).  
3. Pack each required item once.  
4. Seal the box when all required items are packed.  

## Retrieved Lessons  
- **conditional-item-pack**: Items **c** (Birthday card) are conditionally required based on `birthday` being true.  
- **multi-select-gb07-r03/r09**: Items **a** (Tea) and **b** (Cookies) are required when `first_order` is true.  

## Execution Checklist  
1. Confirm order attributes: `birthday=true`, `first_order=true`.  
2. Pack item **a (Tea)** — required for `first_order=true`.  
3. Pack item **b (Cookies)** — required for `first_order=true`.  
4. Pack item **c (Birthday card)** — required for `birthday=true`.  
5. Verify no other items are required (e.g., **d, e, f, x, y** are not conditionally required by the current attributes).  
6. Call `seal()` when exactly three items (**a**, **b**, **c**) are packed.  

## Cautions  
- Do not assume items are required based on name matching attributes (e.g., "birthday card" does not automatically mean it's required for all birthday orders).  
- Verify that each item is required by exactly two attributes or fewer.  
- Avoid adding items not explicitly required by the conditional rules (e.g., **d, e, f, x, y** are not required here).  
- Ensure only one unit of each required item is packed.  

Current observations and environment feedback always override this skill.