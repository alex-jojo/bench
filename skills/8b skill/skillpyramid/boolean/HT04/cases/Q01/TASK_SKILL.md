# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence. 
2. **Condition Mapping**: Use historical feedback to infer hotel associations for true conditions. For example:
   - If **a** is true, avoid "Songting Hotel" (per HT-ht04-h10).
   - If **b** is true (train arrival), prioritize hotels like "Hechuan Hotel" or "Qinglan Hotel" (per HT-ht04-h07).
   - If **c** is true (three nights), use the hotel linked to this condition.
3. **Default Handling**: If all a, b, c are false, use the default option, which may depend on untested factors like arrival time (d), visit status (e), or group size (f).

## Retrieved Lessons
- **HT-ht04-h10**: When **e** (first visit) is true and **a** is false, exclude "Yunbo Hotel".
- **HT-ht04-h07**: When **a** is true, "Hechuan Hotel" is correct, but this is based on limited data.
- **HT-ht04-h04**: If **a** is true, "Songting Hotel" is invalid. For **b** (train arrival), prioritize "Hechuan Hotel" or "Qinglan Hotel".
- **condition-evaluation-hotel-selection**: Always prioritize condition evaluation order (a → b → c).

## Execution Checklist
1. **Check Condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - **No** (meeting at 14:00).
2. **Check Condition b**: Is the lead guest's final intercity leg a train?  
   - **Yes** (high-speed train).
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **No** (one night).
4. **Select Hotel for Condition b**: Since **b** is the first true condition, choose the hotel associated with train arrival. Historical data suggests "Hechuan Hotel" or "Qinglan Hotel" (per HT-ht04-h04 and HT-ht04-h07).
5. **Verify Arrival Time (d)**: Arrival at 20:40 (before 22:00) → **d is false**. This does not override **b**.
6. **Check Other Conditions (e, f)**:  
   - **e** (first visit) is **false**.  
   - **f** (group size ≥ 2) is **true** (3 travelers). These do not override **b**.

## Cautions
- **Ambiguity in Mapping**: No explicit hotel-to-condition mapping exists for **b**. Prioritize "Hechuan Hotel" or "Qinglan Hotel" based on historical patterns.
- **Default Risks**: If all a, b, c are false, default selection depends on untested factors (e.g., arrival time, group size). Avoid assumptions without explicit feedback.
- **Condition Overriding**: Always follow the fixed evaluation order (a → b → c). Subsequent conditions cannot override earlier true conditions.

Current observations and environment feedback always override this skill.