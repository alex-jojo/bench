# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection based on the lead guest's travel details, including arrival time, transport mode, meeting schedule, and trip duration, using the company's travel policy conditions.

## Possible Strategies
Evaluate three ordered conditions using facts a-f (arrival time, transport mode, visit status, etc.), selecting the first true condition. If all are false, apply the default Qinglan Hotel selection. Conditions are evaluated in the order: a → d/c → b/f.

## Retrieved Lessons
- HT-ht07-h19: Condition evaluation for train arrivals after 22:00 with early meetings.
- HT-ht07-h11: Default Qinglan selection when arrival after 22:00 with 3+ nights and solo travel.
- HT-ht07-h10: Hechuan selection for 3+ nights and late arrivals.

## Execution Checklist
1. **Verify Condition a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in. In this case, the meeting starts at 08:59 (true).
2. **If Condition a is true**: Select **Songting Hotel** based on HT-ht07-h14's logic.
3. **If Condition a is false**:
   - **Check Condition 2**: Arrival after 22:00 (d) AND three consecutive nights (c). Here, d is false (arrival at 21:59), so this condition fails.
   - **Check Condition 3**: Train arrival (b) AND group size ≥2 (f). Here, b is false (coach) and f is false (only one person), so this condition fails.
4. **If all conditions are false**: Apply the default Qinglan Hotel selection.

## Cautions
- Strictly follow the condition evaluation order (a → d/c → b/f).
- Correctly interpret local time references (e.g., 21:59 is before 22:00).
- Account for transport type distinctions (coach ≠ train).
- Ensure that group size (f) is accurately determined (only one person in this case).

Current observations and environment feedback always override this skill.