# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel Selection based on company travel policy using ordered conditions (a-f) and trip metadata.

## Possible Strategies
Evaluate conditions in strict priority order (a → b → c → d → e → f). Apply the first true condition's corresponding hotel rule. If no conditions are true, use the default hotel.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order. Each of the six facts (a-f) is used exactly once across the three conditions.
- **HT-ht06-h02**: When a (meeting before 09:00), b (train arrival), and c (≥3 nights) are true, **Qinglan Hotel** is selected.
- **HT-ht06-h03**: When a (meeting before 09:00) and e (first visit) are true, **Songting Hotel** is selected.
- **HT-ht06-h08**: When a is true but other conditions (e.g., f) are true, **Songting Hotel** may not be correct.
- **HT-ht06-h13**: When d (arrival ≥22:00), b (train), and e (first visit) are true, **Songting Hotel** is not the correct choice.

## Execution Checklist
1. **Parse Trip Metadata**:
   - a = Meeting starts before 09:00 on the morning after check-in (false: 09:10).
   - b = Final intercity leg is a train (true: train arrival).
   - c = ≥3 consecutive nights (true: 5 nights).
   - d = Arrival ≥22:00 on check-in date (false: 21:15).
   - e = First visit to the city (true).
   - f = ≥2 travelers (false: traveling alone).

2. **Evaluate Conditions in Order**:
   - **Condition 1**: a (false) → Skip.
   - **Condition 2**: b AND c (true AND true → true) → Select **Qinglan Hotel** (per HT-ht06-h02).
   - **Condition 3**: d AND e (false AND true → false) → Skip.
   - **Default**: Not used since Condition 2 is true.

3. **Verify Against Conflicts**:
   - HT-ht06-h03 (a AND e) is false due to a being false.
   - HT-ht06-h08 (a true but f true) does not apply here.
   - HT-ht06-h13 (d AND b AND e) is false due to d being false.

## Cautions
- Ensure conditions are evaluated in the exact specified order (a → b → c → d → e → f).
- Verify that each of the six facts is used exactly once across the three conditions.
- Confirm arrival time comparisons use local time and proper date boundaries (e.g., 21:15 is before 22:00 on the check-in date).
- Default hotel applies only when all three conditions are false.

Current observations and environment feedback always override this skill.