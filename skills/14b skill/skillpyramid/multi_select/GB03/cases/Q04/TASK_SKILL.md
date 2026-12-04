# Gift Box Packing for First Order  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box for a customer's first order, including required items based on the `first_order` attribute and excluding extraneous items.  

## Possible Strategies  
1. Use the packing policy to evaluate shelf items against the `first_order` attribute.  
2. Include base items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `first_order` is true.  
3. Exclude items not conditionally required by the policy (e.g., `c`, `e`, `f`, `x`, `y`).  
4. Seal the box only after confirming all required items are present once and no extras are included.  

## Retrieved Lessons  
- **multi-select-gb03-r13**: Conditional inclusion logic for items like `d` (Tasting sample) when `first_order` is true.  
- **multi-select-gb03-r16**: Base item inclusion (`a`, `b`, `d`) for first orders, regardless of other attributes.  
- **multi-select-gb03-r12**: Attribute-based evaluation to ensure items are only added when explicitly required.  

## Execution Checklist  
1. Confirm `first_order` is true in the order attributes.  
2. Pack **one unit each** of `a` (Tea), `b` (Cookies), and `d` (Tasting sample).  
3. Do **not** include items `c`, `e`, `f`, `x`, or `y` (not required for this profile).  
4. Verify the box contains exactly `a`, `b`, and `d` with no duplicates or extras.  
5. Call `seal()` only when all required items are present and no other items are in the box.  

## Cautions  
- Avoid adding items not explicitly required by the policy (e.g., `c`, `e`, `f`).  
- Do not include extra copies of required items (e.g., multiple `a`, `b`, or `d`).  
- Ensure the box is sealed **only after** all required items are confirmed.  

Current observations and environment feedback always override this skill.