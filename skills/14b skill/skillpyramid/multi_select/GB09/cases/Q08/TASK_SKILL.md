# Gift Box Packing for Courier & Member Profile  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Gift-box packing for orders with `courier: true` and `member: true`, ensuring exactly one unit of required items is packed and sealed.  

## Possible Strategies  
1. Use attribute-based item selection from retrieved skills (e.g., `courier: true` requires `f`, while `member: true` may influence item inclusion indirectly).  
2. Avoid items explicitly marked as unneeded in historical profiles (e.g., `e` for this profile).  
3. Seal only when required items are present in exact quantities.  

## Retrieved Lessons  
- **multi-select-gb09-r09**: Confirms `a`, `b`, and `f` are required for `courier: true` profiles, while `e` is unneeded.  
- **multi-select-gb09-r18**: Links `f` to `courier: true` and suggests `a`/`b` may depend on `first_order`, but this is false in the current profile.  
- **multi-select-gb09-r20**: Reinforces the "exactly one unit" rule and warns against overpacking (e.g., `y` caused failure in similar profiles).  

## Execution Checklist  
1. **Check order attributes**: Confirm `courier: true` and `member: true` (current profile).  
2. **Pack required items**:  
   - Use `pack("a")` (Tea) and `pack("b")` (Cookies) based on historical inclusion for `courier: true`.  
   - Use `pack("f")` (Extra cushioning pad) as required by `courier: true`.  
3. **Avoid unneeded items**:  
   - Skip `e` (Decorative ribbon) as it was unneeded in R09.  
   - Skip `c`, `d`, `x`, `y` due to no evidence of requirement under current attributes.  
4. **Seal the box**: Call `seal()` only when `a`, `b`, and `f` are present in the box with no extras.  

## Cautions  
- Do not assume `member: true` adds new requirements; historical data shows it may not influence item selection directly.  
- Verify that `first_order: false` excludes items tied to first-time purchases (e.g., `a`/`b` in R16).  
- Overpacking (e.g., adding `e` or `y`) will fail the task despite partial rewards.  

Current observations and environment feedback always override this skill.