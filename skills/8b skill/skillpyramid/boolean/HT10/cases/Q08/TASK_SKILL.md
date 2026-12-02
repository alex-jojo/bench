# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c in order and applying priority rules from condition-a logic; use default logic if all conditions fail.

## Possible Strategies
1. Check if condition `a` (meeting before 09:00) is true
2. If false, check condition `b` (train arrival)
3. If false, check condition `c` (three consecutive nights)
4. If all three are false, use default logic

## Retrieved Lessons
- **Condition-a priority rules**: Exclude Hechuan Hotel when `a` is true; prioritize Yunbo > Qinglan > Songting
- **Three-night stay logic**: Select Qinglan Hotel when `c` is true and `a` is false
- **First visit logic**: Use condition `e` (first visit) as a tiebreaker when multiple conditions apply

## Execution Checklist
1. **Check condition `a`**: 
   - Meeting time is 09:30 (after 09:00) → **false**
2. **Check condition `b`**: 
   - Intercity leg is a flight (not train) → **false**
3. **Check condition `c`**: 
   - Stay is 3 consecutive nights → **true**
4. **Apply condition `c` logic**: 
   - Select **Qinglan Hotel** when `c` is true and `a` is false
5. **Verify other conditions**: 
   - `d` (arrival at 23:00) and `e` (first visit) are true but not part of the ordered conditions
   - `f` (only one person) is false but not part of the ordered conditions

## Cautions
- Conditions are evaluated in strict order (a → b → c)
- Flight arrivals (b=false) require different handling than train arrivals
- Ensure priority rules from condition-a logic are applied only when `a` is true
- Default logic applies only when all three conditions (a, b, c) are false

Current observations and environment feedback always override this skill.