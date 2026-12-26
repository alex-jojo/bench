# Gift Box Packing for Birthday and First-Order Profiles  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box for orders where `birthday` is true and `first_order` is true, following item inclusion rules derived from historical profiles and delegated atomic skills.  

## Possible Strategies  
1. **Delegated Birthday Card Inclusion**: Use the `include-birthday-card-when-birthday-true` atomic skill to conditionally add item `c` (Birthday card).  
2. **First-Order Item Inclusion**: Pack items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) as observed in historical profiles for `first_order: true`.  
3. **Exclusion of Non-Required Items**: Avoid adding items like `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by attributes (not the case here).  

## Retrieved Lessons  
- **multi-select-gb04-r08**: Confirms `c` (Birthday card) is required when `birthday` is true.  
- **multi-select-gb04-r16**: Observes that `a`, `b`, and `d` are packed when `first_order` is true.  
- **multi-select-gb04-r15**: Validates conditional packing based on `first_order` and `birthday` attributes.  

## Execution Checklist  
1. **Verify Order Attributes**: Confirm `birthday: true` and `first_order: true` from the order slip.  
2. **Pack Required Items**:  
   - Use the `include-birthday-card-when-birthday-true` skill to add `c` (Birthday card).  
   - Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) as required by `first_order: true`.  
3. **Seal the Box**: Ensure exactly one unit of each required item (`c`, `a`, `b`, `d`) is present and no extraneous items are included.  

## Cautions  
- Do not assume item inclusion rules for `e`, `f`, `x`, or `y` unless explicitly required by attributes.  
- Verify that `gift_wrap` and `courier` are false (as in the current profile) to avoid unnecessary additions.  
- If historical data conflicts (e.g., differing item inclusion rules), prioritize the most recent or explicitly rewarded examples (e.g., R16).  

Current observations and environment feedback always override this skill.