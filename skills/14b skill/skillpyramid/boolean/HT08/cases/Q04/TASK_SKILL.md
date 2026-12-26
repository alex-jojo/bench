# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate contract hotel for a business trip based on the company's travel policy, considering check-in timing, travel mode, and trip duration.

## Possible Strategies
Evaluate conditions in order: a (meeting time), b (travel mode), c (consecutive nights). If all are false, apply the default. Use the evaluate-condition-a-check skill first to determine condition a's status.

## Retrieved Lessons
- HT-ht08-h10: Hechuan Hotel is selected if the booking covers three consecutive nights (c = true) and the lead guest arrives at or after 22:00 (d = true), but only after confirming condition a is false.
- HT-ht08-h16: Qinglan Hotel is selected if the lead guest arrives by train (b = true) and has a meeting before 09:00 (a = true).
- evaluate-condition-a-check: Condition a is evaluated by comparing the meeting time to 09:00 on the morning after check-in.
- HT-ht08-h18: Qinglan Hotel is explicitly excluded when the arrival time meets d = true (arrival at or after 22:00).

## Execution Checklist
1. **Evaluate Condition a** using the evaluate-condition-a-check skill:
   - Confirm the meeting starts strictly before 09:00 on the morning after check-in.
   - In this case, the meeting starts at 09:10 → condition a is false.

2. **Evaluate Condition b**:
   - Check if the lead guest's final intercity leg is a train (b = true).
   - The guest arrives by car → condition b is false.

3. **Evaluate Condition c**:
   - Confirm the booking covers at least three consecutive nights (c = true).
   - The trip is for 2 consecutive nights → condition c is false.

4. **Apply Default Selection**:
   - Since conditions a, b, and c are all false, use the default hotel selection.
   - From retrieved lessons, Qinglan Hotel is excluded when d = true (arrival at 23:10 meets this).
   - The remaining options are Songting Hotel, Yunbo Hotel, and Hechuan Hotel.
   - No explicit default is defined in conditions, but based on the absence of conditions a, b, c being true and the exclusion of Qinglan, the default is likely **Songting Hotel**.

## Cautions
- Always evaluate condition a first using the dedicated skill.
- Qinglan Hotel is explicitly excluded when d = true (arrival after 22:00).
- Condition b (train arrival) overrides other rules only if a is false.
- The default selection must be determined based on the absence of all three conditions and exclusion of Qinglan when applicable.

Current observations and environment feedback always override this skill.