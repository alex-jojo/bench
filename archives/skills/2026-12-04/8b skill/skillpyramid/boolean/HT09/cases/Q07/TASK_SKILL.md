# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the company's travel policy using condition evaluation and lead guest details, ensuring compliance with the specified criteria.

## Possible Strategies
1. Evaluate conditions in the order of priority (a → b → c) as defined by the task structure.
2. Use the first true condition to determine the hotel selection.
3. If all conditions are false, apply the default hotel option.

## Retrieved Lessons
- **Condition a (Meeting Timing):** If the meeting starts before 09:00 on the day after check-in, prioritize hotels with morning-focused amenities.
- **Condition b (Train Arrival):** If the lead guest arrives by train, prioritize hotels with train-specific amenities.
- **Condition c (Consecutive Nights):** If the booking covers at least three consecutive nights, prioritize hotels with extended stay options.
- **Fact e (First Visit):** If the lead guest is visiting for the first time, prioritize hotels with first-time visitor amenities.
- **Default Logic:** If all conditions are false, select the default hotel option based on historical feedback.

## Execution Checklist
1. **Check Condition a:** Determine if the meeting starts strictly before 09:00 on the day after check-in.
   - **True:** Proceed to evaluate condition b.
   - **False:** Proceed to evaluate condition b.
2. **Check Condition b:** Determine if the lead guest's final intercity leg is a train.
   - **True:** Select hotel based on train-specific amenities (e.g., Qinglan Hotel).
   - **False:** Proceed to evaluate condition c.
3. **Check Condition c:** Determine if the booking covers at least three consecutive nights.
   - **True:** Select hotel based on extended stay options (e.g., Yunbo Hotel).
   - **False:** Proceed to default logic.
4. **Default Logic:** If all conditions are false, select the default hotel option (e.g., Songting Hotel).
5. **Fact e (First Visit):** If the lead guest is visiting for the first time, override the default logic and select a hotel with first-time visitor amenities (e.g., Yunbo Hotel).

## Cautions
- **Condition Order:** Ensure conditions are evaluated in the order a → b → c to maintain policy compliance.
- **First Visit Override:** Fact e (first visit) may override default logic if applicable.
- **Train Arrival Priority:** Condition b (train arrival) takes precedence over condition a if both are true.
- **Historical Feedback:** Default logic should be validated against historical feedback to ensure accuracy.
- **Time Sensitivity:** Accurate timing data is critical for evaluating conditions a and d.

Current observations and environment feedback always override this skill.