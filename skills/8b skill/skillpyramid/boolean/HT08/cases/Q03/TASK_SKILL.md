# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a → b → c in order, applying the first true condition's hotel selection strategy. If all conditions fail, use the default option.

## Possible Strategies
1. **Condition a (meeting before 09:00)**: True (08:59 meeting). Prioritize hotels aligned with early morning meetings.
2. **Condition b (train arrival)**: False (intercity coach, not train).
3. **Condition c (three consecutive nights)**: True (3-night booking). 
4. **Default**: Hechuan Hotel (if all conditions fail).

## Retrieved Lessons
- **Condition-a logic**: Hotels mapped to condition a (Songting, Qinglan, Hechuan) are prioritized when a is true. 
- **Condition c logic**: Excludes Qinglan Hotel when c is true (based on historical feedback). 
- **Evaluation order**: Strictly follow a → b → c sequence. 

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:59 → **True**.
2. **Check condition b**: Arriving by coach → **False** (train required for b = true).
3. **Check condition c**: 3-night booking → **True**.
4. **Apply first true condition (a)**: Use condition-a hotel selection (Songting, Qinglan, Hechuan).
5. **Exclude Qinglan**: Condition c is true, so Qinglan is excluded (per HT-ht08-h12).
6. **Final selection**: From remaining options (Songting, Hechuan), prioritize based on condition-a logic. Historical feedback rules out Hechuan in similar scenarios, so **Songting Hotel** is selected.

## Cautions
- **Condition a takes precedence**: Even if c is true, a overrides it.
- **Qinglan exclusion**: Only applies when c is true and a is false. 
- **Default fallback**: Hechuan is only used if all conditions (a, b, c) are false. 

Current observations and environment feedback always override this skill.