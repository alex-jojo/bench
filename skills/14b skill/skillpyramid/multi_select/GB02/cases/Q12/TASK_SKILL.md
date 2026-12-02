# Gift Box Packing for Profile-17  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack tea (a), cookies (b), and decorative ribbon (e) based on gift_wrap attribute, with verification for exact unit counts  

## Possible Strategies  
1. Use shared logic for decorative ribbon (e) when gift_wrap is true  
2. Pack tea (a) and cookies (b) unconditionally for non-member, non-first-order customers  
3. Seal only when exactly one unit of required items is present  

## Retrieved Lessons  
- **pack-decorative-ribbon-and-cushioning-pad**: "Pack decorative ribbon (e) when gift_wrap is true and cushioning pad (f) when courier is true"  
- **multi-select-gb02-r18**: "Gift Box Packing Skill (Profile-17) with reusable ribbon/cushioning logic"  

## Execution Checklist  
1. Confirm `gift_wrap` is true (current profile)  
2. Pack `a` (Tea) and `b` (Cookies) unconditionally (non-member, non-first-order)  
3. Pack `e` (Decorative ribbon) using shared logic for gift_wrap  
4. Verify box contains exactly one unit of `a`, `b`, and `e` with no extras  
5. Call `seal()` only when all required items are present and no duplicates  

## Cautions  
- Avoid adding cushioning pad (f) when courier is false  
- Do not include birthday card (c) when `birthday` is false  
- Ensure exactly one unit of each required item before sealing  

Current observations and environment feedback always override this skill.