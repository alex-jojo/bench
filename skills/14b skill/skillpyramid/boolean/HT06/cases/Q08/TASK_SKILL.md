# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, which evaluates arrival time, transport mode, stay duration, and other conditions in a specific order.

## Possible Strategies
Evaluate three ordered conditions derived from the task structure:
1. Check if the lead guest arrives after 22:00 on check-in (d) and has a three-night stay (c) while traveling by train (b) [from HT-ht06-h11].
2. Check if the lead guest's final intercity leg is a train (b) and the party includes ≥2 people (f) [from HT-ht06-h17].
3. Check if the first meeting starts before 09:00 on the day after check-in (a) [from HT-ht06-h03].

If none of these conditions are true, use the default fallback to Qinglan Hotel [from HT-ht06-h01].

## Retrieved Lessons
- HT-ht06-h11: Combines arrival time (d), train travel (b), and three-night stay (c) to select Yunbo Hotel.
- HT-ht06-h17: Selects Qinglan Hotel if the final intercity leg is a train (b) and the party includes ≥2 people (f).
- HT-ht06-h01: Uses a fallback to Qinglan Hotel when all six conditions (a, c, d, b, e, f) are false.

## Execution Checklist
1. Parse trip details to identify facts:
   - a: Meeting starts before 09:00 on the day after check-in? (False, meeting at 09:10)
   - b: Final intercity leg is a train? (False, arrived by car)
   - c: Booking covers ≥3 consecutive nights? (False, 2 nights)
   - d: Arrival ≥22:00 on check-in date? (True, 23:10)
   - e: First visit to the city? (False, visited before)
   - f: ≥2 people on trip? (False, traveling alone)

2. Evaluate conditions in order:
   - Condition 1: d AND b AND c? (False, b and c are false)
   - Condition 2: b AND f? (False, both are false)
   - Condition 3: a? (False, meeting at 09:10)

3. If all conditions are false, select the default hotel:
   - Fallback to Qinglan Hotel (as per HT-ht06-h01)

## Cautions
- Ensure each of the six facts is used exactly once across the three conditions.
- Default selection only applies when all three conditions are false.
- Arrival time comparisons must use local time as specified.
- Do not assume any condition mapping unless explicitly defined in the task structure.

Current observations and environment feedback always override this skill.