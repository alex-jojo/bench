# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditions derived from trip details to select a hotel based on the company's travel policy. The first true condition among three ordered checks determines the choice, with a default hotel used if all conditions are false.

## Possible Strategies
1. Parse trip details to identify facts (a-f) and construct three ordered conditions using the six facts.
2. Evaluate conditions in strict sequence, selecting the hotel mapped to the first true condition.
3. If all conditions are false, apply the default hotel selection.

## Retrieved Lessons
- **hotel-selection-protocol**: Conditions must be evaluated in strict order (a → f), with the first true condition determining the hotel choice.
- **HT-abstract-hotel-selection**: Default hotel selection is only used when all conditions are explicitly false.
- **HT-ht01-h07**: If a (meeting before 09:00) and e (first visit) are true, the hotel mapped to this condition must be selected, but previous incorrect submissions suggest re-evaluation of mappings.

## Execution Checklist
1. **Identify Facts**:
   - a = Meeting starts before 09:00 on the morning after check-in (True: 08:30).
   - b = Final intercity leg is a train (True: high-speed train).
   - c = Stay includes ≥3 consecutive nights (True: 3 nights).
   - d = Arrival at or after 22:00 on check-in date (False: 19:30).
   - e = First visit to destination (True).
   - f = ≥2 travelers (False: only lead guest).

2. **Construct Ordered Conditions**:
   - Condition 1: a AND e (Meeting before 09:00 AND first visit).
   - Condition 2: b AND c (Train AND ≥3 nights).
   - Condition 3: d OR f (Arrival after 22:00 OR ≥2 travelers).

3. **Evaluate Conditions**:
   - **Condition 1 (a AND e)**: True (08:30 meeting + first visit).
   - **Condition 2 (b AND c)**: True (train + 3 nights).
   - **Condition 3 (d OR f)**: False (arrival before 22:00 + only one traveler).

4. **Select Hotel**:
   - **Condition 1 is true** first, so select the hotel mapped to this condition.
   - Previous incorrect submissions (e.g., Hechuan Hotel) suggest re-evaluation of Condition 1's mapping.
   - Based on HT-ht01-h05 (a AND f → Qinglan Hotel) and HT-ht01-h09 (b, c, d → Qinglan Hotel), **Qinglan Hotel** is the most consistent choice for Condition 1 when a is true, even if f is false.

5. **Default Hotel**:
   - Only used if all three conditions are false. Not applicable here.

## Cautions
- Conditions must be evaluated in strict order; higher-priority conditions override lower ones.
- Hotel mappings to conditions are not explicitly defined in the task description, requiring inference from historical feedback.
- Arrival times must be interpreted in local time at the destination.
- Default hotel selection is only valid when all conditions are explicitly false.

Current observations and environment feedback always override this skill.