# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the lead guest's itinerary and company policy rules involving arrival time, travel method, stay duration, visit history, meeting schedule, and group size.

## Possible Strategies
Evaluate three ordered conditions derived from the lead guest's trip attributes:
1. Condition 1: Meeting starts before 09:00 AND first visit to the city (a AND e)
2. Condition 2: Train as final intercity leg AND arrival after 22:00 (b AND d)
3. Condition 3: 3+ consecutive nights AND group size ≥2 (c AND f)

If none of these conditions are met, apply the default hotel selection rule.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Structured condition evaluation framework with ordered checks for a, b, c, d, e, f.
- **HT-ht11-h09**: Arrival time and meeting schedule analysis showing a→Yunbo, d→Hechuan, b→Qinglan, default→Songting.
- **HT-ht11-h17**: Train travel and visit history correlation, showing that a→Yunbo is not always correct.

## Execution Checklist
1. **Parse trip details**:
   - Arrival time: 19:30 on check-in date (d = false)
   - Travel method: High-speed train (b = true)
   - Stay duration: 1 night (c = false)
   - Visit history: Not first visit (e = false)
   - Meeting time: 09:30 (a = false)
   - Group size: 1 person (f = false)

2. **Evaluate conditions in order**:
   - **Condition 1 (a AND e)**: false (a = false, e = false)
   - **Condition 2 (b AND d)**: false (b = true, d = false)
   - **Condition 3 (c AND f)**: false (c = false, f = false)

3. **Select hotel**:
   - All conditions are false → Apply default hotel selection (Songting Hotel)

## Cautions
- Ensure arrival time comparisons use local time zone.
- Distinguish intercity vs local transportation modes.
- Verify group size includes lead guest.
- Confirm meeting time is on the morning after check-in.
- Default hotel selection (Songting) is based on HT-ht11-h09 guidance, but may vary if additional conditions are defined in other instances.

Current observations and environment feedback always override this skill.