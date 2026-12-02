# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a, b, c, d, e, f in strict order and applying the company's travel policy mapping.

## Possible Strategies
1. Evaluate conditions in order: a > b > c > d > e > f.
2. Map the first true condition to the corresponding hotel:
   - **Condition b (train arrival)**: Select **Hechuan Hotel** (as per HT-ht07-h14).
   - **Condition a (meeting before 09:00)**: Select **Songting Hotel** (as per HT-ht07-h06).
   - **Condition c (3+ nights)**: Select **Yunbo Hotel** (as per HT-ht07-h16).
   - **Condition d (arrival after 22:00)**: Select **Qinglan Hotel** (as per HT-ht07-h16).
   - **Condition e (first visit)**: Select **Yunbo Hotel** (as per HT-ht07-h16).
   - **Condition f (group travel)**: Select **Songting Hotel** (as per HT-ht07-h06).
3. Default to **Qinglan Hotel** if all conditions are false.

## Retrieved Lessons
- **HT-ht07-h14**: Prioritize Hechuan Hotel when train arrival (b = true) is the first true condition.
- **HT-ht07-h06**: Songting Hotel is selected when train arrival (b = true) is the first true condition.
- **HT-ht07-h16**: Overrides for conditions c (Yunbo Hotel) and d (Qinglan Hotel) apply when true.
- **Condition-evaluation-process**: Strict order evaluation (a > b > c > d > e > f) determines the selection.

## Execution Checklist
1. **Check condition a**: Is the meeting before 09:00?  
   - *No* (meeting starts at 09:10). Proceed to condition b.
2. **Check condition b**: Is the lead guest arriving by train?  
   - *Yes* (intercity train). Select **Hechuan Hotel** (as per HT-ht07-h14).
3. **Verify no conflicting conditions**: Ensure no higher-priority conditions (a, c, d, e, f) are true.  
   - *No conflicts*. Final selection: **Hechuan Hotel**.

## Cautions
- Conflicts between skills mapping condition b to different hotels (Hechuan vs. Songting) require prioritizing the first true condition in the evaluation order.
- Ensure the lead guest’s first visit (e = true) and trip duration (c = true) do not override condition b.
- Default to Qinglan Hotel only if all conditions are false.