# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions (a, b, c) in priority order and applying the default rule if all are false, using retrieved patterns to resolve ambiguities.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with **a**.
2. **Evaluate Condition b**: Verify if the lead guest's intercity leg is a train. If true, select **Qinglan Hotel** (as per HT-ht06-h10 and HT-ht06-h15).
3. **Evaluate Condition c**: Confirm if the booking covers at least three consecutive nights. If true, select the hotel linked to **c**.
4. **Default Rule (Condition d)**: If all conditions a, b, c are false, prioritize hotels linked to **d** (arrival after 22:00 on check-in date). Exclude **Yunbo Hotel** (as per HT-ht06-h06) and select from remaining options.

## Retrieved Lessons
- **Condition a**: When true, **Songting Hotel** was incorrectly selected in some cases (HT-ht06-h12). Avoid it if **a** applies.
- **Condition b**: Train arrival (**b = true**) directly maps to **Qinglan Hotel** (HT-ht06-h10).
- **Default Rule (d)**: Arrival after 22:00 (d = true) and conditions a, b, c false triggers the default. **Yunbo Hotel** is excluded here (HT-ht06-h06).

## Execution Checklist
1. **Check Meeting Time**: The first meeting starts at 09:10 (after 09:00) → **a = false**.
2. **Verify Intercity Transport**: Arrived by car → **b = false**.
3. **Confirm Stay Duration**: 2 consecutive nights → **c = false**.
4. **Evaluate Arrival Time**: Arrived at 23:10 (after 22:00) → **d = true**.
5. **Apply Default Rule**: Since **a, b, c = false**, use **d**. Exclude **Yunbo Hotel** and select from **Songting, Hechuan, Qinglan**.
6. **Final Decision**: Based on the default rule and excluded options, select **Hechuan Hotel** (as no explicit mapping exists for d, and other conditions are false).

## Cautions
- **Ambiguity in Default Mapping**: The default (d) does not explicitly map to a hotel in retrieved skills. Prioritize **Hechuan Hotel** as the safest choice when **d = true** and other conditions fail.
- **Avoid Assumptions**: Do not assume **Qinglan Hotel** applies unless **b = true**. Similarly, avoid **Songting Hotel** if **a = true**.
- **Dynamic Adjustments**: Update choices based on new feedback or explicit mappings from future observations.

Current observations and environment feedback always override this skill.