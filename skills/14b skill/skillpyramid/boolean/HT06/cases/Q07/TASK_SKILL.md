# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on company policy, using three ordered conditions derived from arrival time, travel mode, stay duration, and guest details.

## Possible Strategies
Evaluate three ordered conditions using the facts (a-f) from the trip details:
1. Check if the first meeting starts before 09:00 (a = true) and the lead guest is visiting for the first time (e = true).
2. Check if the arrival is after 22:00 on check-in (d = true) and the stay is at least three nights (c = true).
3. Check if the final intercity leg is a train (b = true) and there are ≥2 travelers (f = true).

If none of these conditions are met, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- HT-ht06-h11: Uses d (arrival after 22:00), b (train), and c (3+ nights) to select Yunbo Hotel
- HT-ht06-h17: Uses b (train) and f (≥2 people) to select Qinglan Hotel
- HT-ht06-h03: Uses a (meeting before 09:00) to select Songting Hotel when true

## Execution Checklist
1. Parse trip details to extract facts:
   - a: Meeting starts before 09:00 (true)
   - b: Final intercity leg is a train (false)
   - c: Stay is ≥3 nights (true)
   - d: Arrival after 22:00 on check-in (true)
   - e: First visit to the city (true)
   - f: ≥2 people on trip (false)

2. Evaluate conditions in order:
   - Condition 1: a (true) AND e (true) → Select Songting Hotel
   - Condition 2: d (true) AND c (true) → Select Hechuan Hotel
   - Condition 3: b (false) AND f (false) → Skip

3. Select the first true condition:
   - Condition 1 is true (a and e), so Songting Hotel is selected

4. If all conditions are false, use Qinglan Hotel as default

## Cautions
- Conditions must be evaluated in strict order
- Default hotel is only used when all conditions fail
- Must correctly interpret arrival time relative to check-in date
- Train travel status depends on final intercity leg only

Current observations and environment feedback always override this skill.