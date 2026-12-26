# Gift Box Packing Policy (Profile-16)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pack gift boxes for first-time member birthday orders using profile-specific rules and core attribute-based inclusions.  

## Possible Strategies  
1. Use core-packing-rules to handle birthday-triggered items (e.g., Birthday card).  
2. Pack member-exclusive items (Tea, Cookies) based on membership status.  
3. Seal only when the box contains exactly one unit of required items (Tea, Cookies, Birthday card) and no extras.  

## Retrieved Lessons  
- **multi-select-gb01-r15**: Core rules confirm that `courier` triggers `f` (Extra cushioning pad), but this is irrelevant here since `courier` is false.  
- **multi-select-gb01-r03**: Member status (`member`=true) requires `a` (Tea) and `b` (Cookies).  
- **multi-select-gb01-r09**: Birthday (`birthday`=true) triggers `c` (Birthday card) via core rules.  

## Execution Checklist  
1. Confirm `member`=true: Pack `a` (Tea) and `b` (Cookies) once each.  
2. Confirm `birthday`=true: Use core-packing-rules to include `c` (Birthday card).  
3. Verify `courier`=false and `gift_wrap`=false: Exclude `e` (Decorative ribbon) and `f` (Extra cushioning pad).  
4. Ensure the box contains exactly `a`, `b`, and `c` (no duplicates or missing items).  
5. Call `seal()` when requirements are met.  

## Cautions  
- Do not add items like `d`, `e`, `f`, `x`, or `y` unless explicitly required by attributes.  
- Verify attribute evaluations (e.g., `member`, `birthday`) against the order slip to avoid mispacking.  
- If `calls_left` drops below 3, prioritize sealing to avoid exhaustion.  

Current observations and environment feedback always override this skill.