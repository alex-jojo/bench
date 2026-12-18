# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Priority Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in that order. The first true condition determines the hotel.
2. **Exclude Invalid Options**: Use historical feedback to rule out hotels associated with false conditions. For example, Songting Hotel is invalid when condition a is true (HT-ht04-h17).
3. **Default Fallback**: If all primary conditions (a, b, c) are false, use the default option based on secondary factors like arrival time (d) or visit status (e).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: 
  - When true, Songting Hotel is invalid (HT-ht04-h17). 
  - Hechuan Hotel is also excluded when a is true (HT-ht04-h05).
- **Condition b (train arrival)**: 
  - True in this case, but condition a takes precedence (HT-ht04-h05).
- **Condition c (three consecutive nights)**: 
  - False (trip is 2 nights), so it does not override a or b.
- **Default Rule**: 
  - Only applies if a, b, and c are false. Here, a is true, so the default is not used.

## Execution Checklist
1. **Check Condition a**: 
   - The meeting starts at 08:20 (before 09:00), so condition a is **true**.
   - Exclude Songting Hotel (HT-ht04-h17) and Hechuan Hotel (HT-ht04-h05).
2. **Verify Condition b**: 
   - The lead guest arrived by train, so condition b is **true**, but it does not override a.
3. **Confirm Condition c**: 
   - The trip is for 2 nights, so condition c is **false**.
4. **Final Decision**: 
   - Since condition a is true and excludes Songting and Hechuan, the remaining valid options are **Yunbo Hotel** or **Qinglan Hotel**. 
   - Historical feedback (HT-ht04-h10) rules out Yunbo Hotel when e is true, but e is false here. Thus, **Qinglan Hotel** is the safest choice based on available data.

## Cautions
- **Condition Order Matters**: Always prioritize a > b > c. Even if multiple conditions are true, the first true condition determines the hotel.
- **Avoid Overreliance on Defaults**: The default is only used when all primary conditions are false. In this case, a is true, so the default is not applicable.
- **Ambiguity in Mapping**: The exact mapping of conditions to hotels is not explicitly defined. Rely on historical feedback to exclude invalid options.
Current observations and environment feedback always override this skill.