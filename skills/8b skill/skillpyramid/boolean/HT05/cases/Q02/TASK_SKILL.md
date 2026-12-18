# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a-f in order, prioritizing train arrival (b) and check-in timing (d) criteria.

## Possible Strategies
1. Check if the lead guest arrives via train (condition b). 
2. Verify if check-in occurs at or after 22:00 (condition d). 
3. Confirm if the first meeting is before 09:00 (condition a). 
4. Ensure the booking covers three nights (condition c). 
5. Check if this is the lead guest's first visit (condition e). 
6. Confirm if multiple people are traveling (condition f). 

## Retrieved Lessons
- When condition **b** (train arrival) is true and no higher-priority conditions (a, c, d, e, f) are met, select **Yunbo Hotel**.
- If check-in timing (d) is true, **Yunbo Hotel** is selected when combined with train arrival (b).
- Meeting timing (a) affects selection, but it is evaluated before train arrival (b).

## Execution Checklist
- **Check arrival method**: The lead guest's final intercity leg is a high-speed train → **b = true**.
- **Check check-in time**: Arrival at 19:30 (before 22:00) → **d = false**.
- **Check meeting timing**: First meeting at 09:30 (after 09:00) → **a = false**.
- **Check stay duration**: Only one night → **c = false**.
- **Check first visit**: Lead guest has visited before → **e = false**.
- **Check group size**: Only one person → **f = false**.
- **Evaluate conditions in order**: Since **b = true** and all prior conditions (a) are false, select **Yunbo Hotel**.

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c → d → e → f).
- Verify arrival timing against 22:00 cutoff for condition d.
- Confirm single guest status affects e/f conditions.
- Do not override condition b selection with other criteria unless higher-priority conditions are met.

Current observations and environment feedback always override this skill.