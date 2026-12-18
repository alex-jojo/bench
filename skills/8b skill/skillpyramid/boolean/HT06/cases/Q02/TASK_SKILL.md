# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in a specified priority order (a → b → c) and using the first true condition's associated hotel or the default option.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with **a** (e.g., exclude Songting Hotel based on historical feedback).
2. **Evaluate Condition b**: If **a** is false, check if the lead guest's intercity leg is a train. If true, select **Qinglan Hotel** (as per HT-ht06-h10 and HT-ht06-h15).
3. **Evaluate Condition c**: If **b** is false, check if the booking covers at least three consecutive nights. If true, select the hotel linked to **c** (unspecified in retrieved skills, but prioritize this over default).
4. **Default Option**: If all conditions are false, use the default based on arrival time (d), first visit (e), or group size (f).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Exclude Songting Hotel if true (HT-ht06-h01, HT-ht06-h12).
- **Condition b (train arrival)**: Select Qinglan Hotel if true (HT-ht06-h10, HT-ht06-h15).
- **Condition c (three nights)**: No explicit mapping exists in retrieved skills, but prioritize this condition over default.
- **Default (arrival after 22:00)**: Use when all a, b, c are false (HT-ht06-h06).

## Execution Checklist
1. **Check Condition a**: The first meeting starts at 09:30 (false).
2. **Check Condition b**: Arrival via flight (false).
3. **Check Condition c**: Stay is 3 consecutive nights (true). Select hotel linked to **c**.
4. **Default**: Not applicable since **c** is true.

## Cautions
- Avoid Songting Hotel if **a** is true.
- Qinglan Hotel is valid for **b** (train arrival), but **b** is false here.
- No explicit mapping for **c**; prioritize **c** over default.
- Ensure conditions are evaluated in order (a → b → c).

Current observations and environment feedback always override this skill.