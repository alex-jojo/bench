# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, meeting schedules, and travel mode.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions involve meeting time, travel mode, stay duration, and arrival timing.

## Retrieved Lessons
- **HT-ht08-h04**: Prioritize train arrival (condition b) for Yunbo Hotel. If condition b is false, evaluate condition a (meeting time) and condition c (stay duration).
- **HT-ht08-h18**: When arrival is after 22:00 (condition d) and condition b is false, check first visit (e) and group size (f).
- **HT-ht08-h10**: Select Hechuan Hotel when first visit (e) and arrival timing (d) are both true, after confirming train arrival (b) is false.
- **train-arrival-to-yunbo-hotel**: Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true).

## Execution Checklist
1. **Check condition a (meeting time)**: 
   - Meeting starts strictly before 09:00 on the morning after check-in. 
   - In this scenario, the meeting is at 08:45, which is before 09:00 → **Condition a is true**.
   - Use the hotel selection rule for condition a (Songting Hotel per original rule).

2. **Check condition b (train arrival)**: 
   - Lead guest's route is a flight, not a train → **Condition b is false**.
   - Do not delegate to train-specific skills.

3. **Check condition c (stay duration)**: 
   - Trip covers 4 consecutive nights → **Condition c is true**.
   - However, condition a is true and evaluated first, so this is not used.

4. **Check condition d (arrival timing)**: 
   - Arrival is at 00:20 the day after check-in → **Condition d is true**.
   - However, condition a is true and evaluated first, so this is not used.

5. **Check condition e (first visit)**: 
   - Lead guest is visiting for the first time → **Condition e is true**.
   - Not part of the three conditions (a, b, c), so not used for selection.

6. **Check condition f (group size)**: 
   - Only the lead guest is traveling → **Condition f is false**.
   - Not part of the three conditions (a, b, c), so not used for selection.

## Cautions
- Ensure conditions are evaluated in order (a → b → c). 
- Verify arrival timing against the scheduled check-in date. 
- Confirm travel mode and stay duration align with the company's policy. 
- If condition a is true, use Songting Hotel as per the original rule. 
- If condition b is true, use Yunbo Hotel. 
- If condition c is true, use Hechuan Hotel. 
- Default to Qinglan Hotel if none of the conditions are true.

Current observations and environment feedback always override this skill.