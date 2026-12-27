# HotelSelectorBasedOnConditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Condition-based hotel selection for a business trip, evaluating six facts in strict order and applying overrides as defined by the task rules.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (transport type), c (nights) in sequence.  
2. If a is true (meeting before 09:00), select Songting Hotel.  
3. If a is false but b is true (train arrival), select Songting Hotel.  
4. If a and b are false but c is true (3 nights), select Qinglan Hotel.  
5. If all conditions are false, default to Qinglan Hotel.  
6. If d (arrival after 22:00) is true and overrides a, select Hechuan Hotel.  

## Retrieved Lessons
- **HechuanHotelSelector**: Prioritize d over a when both are true.  
- **HT-ht12-h01**: a (meeting before 09:00) directly maps to Songting Hotel.  
- **HotelSelectionWithConditionPriority**: Strict evaluation order (a → b → c → d → e → f) must be maintained.  

## Execution Checklist
- **Check a**: Meeting starts at 08:59 (before 09:00) → **a is true**.  
- **Check b**: Arrival by coach → **b is false**.  
- **Check c**: 3 consecutive nights → **c is true**.  
- **Check d**: Arrival at 21:59 (before 22:00) → **d is false**.  
- **Check e**: Lead guest has visited before → **e is false**.  
- **Check f**: Only one traveler → **f is false**.  

**First true condition is a**, so select **Songting Hotel**.  

## Cautions
- Always verify condition evaluation order (a → b → c → d → e → f).  
- If d is true and a is also true, explicitly override a to select Hechuan Hotel.  
- Ensure e (first visit) is only considered if a, b, c are false.  
- Current observations and environment feedback always override this skill.