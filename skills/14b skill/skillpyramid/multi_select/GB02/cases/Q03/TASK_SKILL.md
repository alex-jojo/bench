# Gift Box Packing for Profile-21  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Conditional item selection for gift boxes based on customer attributes (birthday, first_order, member).  

## Possible Strategies  
1. **Evaluate shelf items** against profile attributes (birthday, first_order, member) using rules derived from historical attempts.  
2. **Pack required items** exactly once, avoiding unneeded items.  
3. **Seal the box** only when all required items are included and no extraneous items are present.  

## Retrieved Lessons  
- **multi-select-gb02-r10**: Items **a (Tea)** and **b (Cookies)** are required when `first_order` is true. **c (Birthday card)** is untested for `birthday=true` but may be required.  
- **multi-select-gb02-r08**: **c (Birthday card)** is required when `birthday=true`.  
- **multi-select-gb02-r15**: Avoid **y (Coaster)** and **x (Brand sticker)** as they are never required.  
- **multi-select-gb02-r06**: **a**, **b**, and **f** are sometimes required, but **f** depends on `courier=true` (not applicable here).  

## Execution Checklist  
1. **Identify required items**:  
   - Pack **a (Tea)** and **b (Cookies)** because `first_order=true`.  
   - Pack **c (Birthday card)** because `birthday=true`.  
   - Do **not** pack **f (Extra cushioning pad)**, **x (Brand sticker)**, **y (Coaster)**, or other items (no evidence of requirement).  

2. **Pack items**:  
   - Use `pack("a")`, `pack("b")`, and `pack("c")` in any order.  

3. **Seal the box**:  
   - Confirm the box contains **a**, **b**, and **c** (no duplicates or extras).  
   - Call `seal()` only when all required items are packed.  

## Cautions  
- Do not assume item requirements based on names (e.g., "Birthday card" may not be required for `birthday=true` without explicit rules).  
- Avoid over-packing: only include items confirmed by attribute-based rules.  
- If `gift_wrap` or `courier` attributes change, re-evaluate item requirements.  

Current observations and environment feedback always override this skill.