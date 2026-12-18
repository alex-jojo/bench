# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the first true condition in the evaluation sequence (a → b → c) or the default option.

## Possible Strategies
1. **Check condition a**: If the first meeting is before 09:00 (true in this case), select **Yunbo Hotel** as it is the first true condition.
2. **Check condition b**: If the lead guest arrives via train (false, as the trip involves a flight), skip.
3. **Check condition c**: If the booking covers at least three consecutive nights (false, as the request covers one night), skip.
4. **Check condition d**: If arrival is at or after 22:00 on the check-in date (true, as arrival is at 00:20 the next day), select **Qinglan Hotel**.
5. **Check condition e**: If this is the lead guest's first visit (false, as they have visited before), skip.
6. **Check condition f**: If at least two people are traveling (false, as only the lead guest is traveling), skip.

## Retrieved Lessons
- **HT-ht11-h09**: Selects **Yunbo Hotel** when condition `a` is the first true condition in the evaluation sequence.
- **HT-ht11-h02**: Selects **Qinglan Hotel** when condition `d` is true and all prior conditions (a, b, c) are false.
- **HT-ht11-h20**: Selects **Hechuan Hotel** when condition `b` is true (train arrival), but this is false here.
- **HT-ht11-h12**: Ensures conditions are evaluated in strict a → b → c order.

## Execution Checklist
1. **Verify condition a**: Meeting starts at 08:45 (before 09:00) → **True**.
2. **Check if condition a is the first true condition**: Conditions b and c are false → **Yes**.
3. **Select hotel based on condition a**: **Yunbo Hotel** (per HT-ht11-h09).
4. **If all conditions are false, use default**: Not applicable here as condition a is true.

## Cautions
- **Condition a takes precedence** over other conditions if true.
- **Flight arrival** (condition b = false) and **single traveler** (condition f = false) affect selection.
- **Arrival at 00:20** (condition d = true) could override if condition a is false, but condition a is true here.
- **Previous visit** (condition e = false) and **one-night stay** (condition c = false) are irrelevant in this case.

Current observations and environment feedback always override this skill.