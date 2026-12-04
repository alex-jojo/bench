# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the lead guest's travel facts (intercity transport, arrival time, stay duration, first-time visit) under company policy.

## Possible Strategies
Evaluate three ordered conditions derived from travel facts (intercity transport type, arrival time, stay duration, first-time visit) to select from four hotels, defaulting to Qinglan if no conditions match.

## Retrieved Lessons
- HT-ht06-h11: Yunbo Hotel is selected when the lead guest arrives after 22:00 (d), takes a train (b), and has a three-night stay (c).
- HT-ht06-h17: Qinglan Hotel is selected when the lead guest's final intercity leg is a train (b) and the party includes ≥2 people (f).
- HT-ht06-h01: Default fallback logic to Qinglan Hotel when all six evaluation conditions (a, c, d, b, e, f) are false.

## Execution Checklist
1. **Evaluate Condition 1**: Check if the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (a). This is false in this case (meeting at 09:10).
2. **Evaluate Condition 2**: Check if the lead guest arrives after 22:00 on the check-in date (d) AND takes a train (b) AND has a three-night stay (c). This is false (arrival at 21:15, d = false).
3. **Evaluate Condition 3**: Check if the lead guest has a three-night stay (c) AND it's their first visit (e). This is true (5-night stay, first visit).
4. **Default Fallback**: If all conditions are false, select Qinglan Hotel. Not applicable here as Condition 3 is true.

## Cautions
- Arrival time must be interpreted in local destination time.
- "Intercity train" includes high-speed and conventional trains.
- "First visit" (e) and "group travel" (f) facts may not always be explicitly stated.
- The mapping of conditions to specific hotels (e.g., Hechuan Hotel for condition 3) is inferred from task structure and retrieved skills, as the task does not explicitly define the hotel mappings.

Current observations and environment feedback always override this skill.