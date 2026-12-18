# Gift Box Packing by Attributes  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which shelf items to pack based on order attributes (birthday, courier, first_order) and ensure the box contains exactly one unit of each required item before sealing.  

## Possible Strategies  
1. Evaluate order attributes: `birthday=true`, `courier=true`, `first_order=true`  
2. Pack items tied to these attributes:  
   - **c (Birthday card)**: Required for `birthday=true`  
   - **e (Decorative ribbon)**: Required for `courier=true`  
   - **b (Cookies)**: Required for `first_order=true`  
   - **a (Tea)**: Required for `courier=true` or `first_order=true`  
3. Exclude items not tied to any attribute (e.g., `d`, `f`, `y`, `x`)  
4. Seal only when the box contains exactly the required items  

## Retrieved Lessons  
- **conditional-item-packing-based-on-order-attributes**: Use attribute-based logic to include/exclude items  
- **multi-select-gb05-r02**: Explicit rules for `birthday`, `courier`, and `first_order`  
- **multi-select-gb05-r13**: Validate absence of unneeded items (e.g., `c` when `birthday=false`)  

## Execution Checklist  
- **Check attributes**: Confirm `birthday=true`, `courier=true`, `first_order=true`  
- **Pack items**:  
  - Call `pack("c")` for Birthday card  
  - Call `pack("e")` for Decorative ribbon  
  - Call `pack("b")` for Cookies  
  - Call `pack("a")` for Tea  
- **Verify**: Ensure no extra items (e.g., `d`, `f`, `y`, `x`) are included  
- **Seal**: Call `seal()` after confirming exactly one unit of each required item  

## Cautions  
- Do not include items not explicitly tied to attributes (e.g., `d`, `f`, `y`, `x`)  
- Avoid packing duplicates or omitting required items  
- Reserve one call for sealing; do not seal until all required items are confirmed  

Current observations and environment feedback always override this skill.