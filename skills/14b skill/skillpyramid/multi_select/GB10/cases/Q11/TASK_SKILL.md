# Gift Box Conditional Packing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack a gift box according to conditional item inclusion rules derived from order attributes (courier, gift_wrap, member, etc.) for a specific customer profile.  

## Possible Strategies  
1. Use the `conditional-item-inclusion` policy to determine required items based on observed order attributes.  
2. Pack exactly one unit of each required item in any order.  
3. Seal the box only when all required items are included and no extras are present.  

## Retrieved Lessons  
- **conditional-item-inclusion**: Determines item inclusion via attributes like `courier` (requires `f`), `gift_wrap` (requires `e`), and `first_order` (requires `a` and `b`).  
- **multi-select-gb10-r13**: Enforces strict adherence to conditional rules, avoiding unneeded items like `d`, `x`, or `y`.  
- **multi-select-gb10-r16**: Highlights that `member` status is not explicitly tied to item inclusion in the provided rules.  

## Execution Checklist  
1. **Check order attributes**: Confirm `courier` (true), `gift_wrap` (true), `member` (true), `birthday` (false), `first_order` (false).  
2. **Apply conditional rules**:  
   - `courier` → include `f` (Extra cushioning pad).  
   - `gift_wrap` → include `e` (Decorative ribbon).  
   - No other attributes trigger additional inclusions (e.g., `birthday` or `first_order` are false).  
3. **Pack required items**: Use `pack("e")` and `pack("f")`.  
4. **Verify box contents**: Ensure only `e` and `f` are present, each exactly once.  
5. **Seal the box**: Call `seal()` when all conditions are met.  

## Cautions  
- Do not include items like `c` (Birthday card) or `a`/`b` (Tea/Cookies) unless explicitly required by attributes (they are not here).  
- Avoid assuming `member` status affects item inclusion unless explicitly stated in rules.  
- If `calls_left` drops below 2 before sealing, prioritize packing required items first.  

Current observations and environment feedback always override this skill.