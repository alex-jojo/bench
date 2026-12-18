# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in a specified priority order (a → b → c) and using the default option if all conditions are false.

## Possible Strategies
1. **Evaluate Condition a**: Check if the first meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with **a** (e.g., exclude Songting Hotel).
2. **Evaluate Condition b**: Verify if the lead guest's intercity leg is a train. If true, select **Qinglan Hotel** (as confirmed by HT-ht06-h10 and HT-ht06-h15).
3. **Evaluate Condition c**: Confirm if the booking covers at least three consecutive nights. If true, select the hotel linked to **c** (e.g., Hechuan Hotel, inferred via elimination).
4. **Default (Condition d)**: If all conditions a, b, c are false, use the default based on arrival timing (e.g., Yunbo Hotel, as ruled out in HT-ht06-h06).

## Retrieved Lessons
- **HT-ht06-h10**: Train arrival (b = true) selects **Qinglan Hotel**.
- **HT-ht06-h06**: Default (d = true) excludes **Yunbo Hotel**.
- **condition-based-hotel-selection**: Prioritize conditions in order a → b → c. If all are false, apply the default.

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00?  
   - **No** (meeting starts at 09:00). Proceed to Condition b.
2. **Check Condition b**: Is the lead guest's intercity leg a train?  
   - **No** (arrived via coach). Proceed to Condition c.
3. **Check Condition c**: Is the booking for three consecutive nights?  
   - **Yes**. Select the hotel linked to **c** (e.g., **Hechuan Hotel** via elimination).
4. **Default**: If all conditions fail, use the default (e.g., **Yunbo Hotel**, but this is not applicable here).

## Cautions
- **Ambiguity in Condition c Mapping**: No explicit hotel is linked to **c** in retrieved skills. Inference via elimination (excluding Songting, Qinglan, Yunbo) suggests **Hechuan Hotel**.
- **Avoid Overriding**: Ensure no other conditions (e.g., d, e, f) override the priority order unless explicitly defined.
- **Dynamic Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.