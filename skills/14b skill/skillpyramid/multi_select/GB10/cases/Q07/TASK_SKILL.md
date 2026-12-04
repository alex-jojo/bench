# Gift Box Policy Execution for Birthday/First Order/Gift Wrap Profile  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box with items required by the order attributes: birthday (true), first_order (true), and gift_wrap (true), ensuring exactly one unit of each required item is included.  

## Possible Strategies  
1. Use atomic rules from retrieved skills to conditionally pack items based on order attributes.  
2. Prioritize items explicitly tied to the profile's active attributes (birthday, first_order, gift_wrap).  
3. Avoid including items not explicitly required by the profile's rules.  

## Retrieved Lessons  
- **multi-select-gb10-r18**: Birthday card (c) is required when `birthday` is true; decorative ribbon (e) is required when `gift_wrap` is true; tasting sample (d) is required when `first_order` is true; cookies (b) are required when `gift_wrap` or `first_order` is true.  
- **multi-select-gb10-r01**: Avoid unconfirmed items like Tea (a) or Coaster (y), which may lead to task failure if packed.  
- **multi-select-gb10-r13**: Confirm exact unit counts for items tied to attributes (e.g., one unit of d for first_order).  

## Execution Checklist  
1. **Check order attributes**: Confirm `birthday`, `first_order`, and `gift_wrap` are all true.  
2. **Pack required items**:  
   - Pack `c` (Birthday card) for `birthday`.  
   - Pack `e` (Decorative ribbon) for `gift_wrap`.  
   - Pack `d` (Tasting sample) for `first_order`.  
   - Pack `b` (Cookies) for `gift_wrap` or `first_order`.  
3. **Verify exclusivity**: Ensure no other items (e.g., `a`, `y`) are included.  
4. **Seal the box**: Only after all required items are present, with exactly one unit each.  

## Cautions  
- Do not pack items not explicitly required by the profile's attributes (e.g., `a`, `f`, `x`, `y`).  
- Ensure no duplicates are added (e.g., multiple units of `c`).  
- If the box contains unneeded items or misses required ones, the task will fail despite partial rewards.  

Current observations and environment feedback always override this skill.