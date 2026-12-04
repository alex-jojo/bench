# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on a company's travel policy that evaluates conditions in a strict priority order (a → b → c).

## Possible Strategies
1. Parse the trip details to identify the truth values of conditions a-f
2. Evaluate conditions in priority order (a first, then b, then c)
3. Map the first true condition to its corresponding hotel
4. Use the default hotel if all conditions are false

## Retrieved Lessons
- When condition **a** is true (meeting before 09:00), **Hechuan Hotel** was incorrectly selected in one case, indicating it's not the correct mapping for **a** (HT-ht04-h05).
- When **a** is true and **e** is false (not first visit), **Songting Hotel** was incorrectly selected, suggesting it should be ruled out under this condition (HT-ht04-h17).
- When **a** is true and **b** is true (train arrival), **Hechuan Hotel** was selected when **e** was true (first visit) (HT-ht04-h19).
- When **a** is true and **e** is false, **Yunbo Hotel** was correctly selected in a similar case (HT-ht04-h15).

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?
   - In this case: Yes (meeting at 08:20)
2. **If a is true**, select the hotel mapped to **a** (not Hechuan, based on HT-ht04-h05 and HT-ht04-h15).
   - Based on HT-ht04-h15, **Yunbo Hotel** is the correct choice when **a** is true and **e** is false.
3. **If a is false**, check condition **b**: Is the final intercity leg a train?
   - In this case: Not needed, as **a** is true.
4. **If b is true**, evaluate auxiliary facts (d, e, f) within this condition's context.
   - In this case: Not needed, as **a** takes precedence.
5. **If all conditions are false**, apply the default hotel (not needed here).

## Cautions
- Do not assume direct mappings between conditions and hotels without explicit evidence from the task's feedback.
- Ensure arrival times are interpreted in local time (as specified in the task).
- Verify that intercity transport type is correctly classified (train vs. other modes).
- When **a** is true, avoid selecting **Hechuan Hotel** based on HT-ht04-h05.
- When **a** is true and **e** is false, **Yunbo Hotel** is likely the correct choice based on HT-ht04-h15.

Current observations and environment feedback always override this skill.