# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on the company's travel policy using the provided trip details and condition evaluations.

## Possible Strategies
Evaluate trip facts against three ordered conditions derived from public task structure. Use the first true condition to select a hotel; if all are false, use the default. Conditions involve arrival time (d), intercity transport (b), meeting times (a), first visit (e), and group size (f).

## Retrieved Lessons
- **HT-ht06-h11**: Yunbo Hotel is selected if the lead guest arrives after 22:00 (d), takes a train (b), and has a three-night stay (c).
- **HT-ht06-h17**: Qinglan Hotel is selected if the lead guest's final intercity leg is a train (b) and the party includes ≥2 people (f).
- **HT-ht06-h03**: Songting Hotel is selected if the lead guest's first meeting after check-in starts strictly before 09:00 (a = true).

## Execution Checklist
1. **Parse trip details** to identify facts (a-f):
   - a: Meeting starts before 09:00 (true in this case)
   - b: Final intercity leg is a train (false, intercity coach)
   - c: Booking covers ≥3 consecutive nights (true)
   - d: Arrival at or after 22:00 on check-in date (true)
   - e: First visit to the city (true)
   - f: ≥2 travelers (true)

2. **Evaluate conditions in order**:
   - Check if **a** is true (meeting at 08:59) → **Songting Hotel** is selected.
   - If **a** is false, check subsequent conditions (c, d, etc.).

3. **Select hotel based on first true condition**:
   - Since **a** is true, **Songting Hotel** is the correct selection.

4. **Default fallback** (if all conditions are false):
   - Use **Qinglan Hotel** as the fallback.

## Cautions
- Ensure correct interpretation of arrival time cutoffs (22:00).
- Distinguish between intercity coach (false for condition b) and train (true for condition b).
- Verify three-night stay requirement for condition c.
- If multiple conditions are true, prioritize the first one in the evaluation sequence.

Current observations and environment feedback always override this skill.