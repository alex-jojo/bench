# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy by evaluating three ordered conditions derived from trip facts (a-f). If all conditions are false, apply the default selection.

## Possible Strategies
1. Parse trip details to identify facts (a-f): 
   - a: Meeting starts before 09:00 on the day after check-in
   - b: Final intercity leg is a train
   - c: Booking covers ≥3 consecutive nights
   - d: Arrival at or after 22:00 on check-in date
   - e: First visit to destination
   - f: ≥2 travelers
2. Evaluate three ordered conditions using these facts (e.g., (a AND e), (b AND c), (d AND f))
3. Map the first true condition to the corresponding hotel option
4. Select the default hotel if all conditions are false

## Retrieved Lessons
- **hotel-selection-protocol**: Evaluates conditions a-f in sequence to select a hotel, using the first true condition or a default if all are false.
- **HT-abstract-hotel-selection**: Provides an abstract framework for hotel selection based on policy conditions, emphasizing strict evaluation order.
- **HT-ht01-h03**: Demonstrates condition evaluation for arrival times, meeting schedules, and intercity transport types, with specific mappings to hotels (e.g., ruling out Hechuan when b AND c are true).

## Execution Checklist
1. **Parse trip details**:
   - Lead guest's final intercity leg: intercity coach (b = false)
   - Booking duration: 3 consecutive nights (c = true)
   - Arrival time: 22:00 (d = true)
   - First visit to city: yes (e = true)
   - Number of travelers: 2 (f = true)
   - Meeting start time: 09:00 (a = false)

2. **Evaluate conditions**:
   - **Condition 1**: a AND e → false AND true = false
   - **Condition 2**: b AND c → false AND true = false
   - **Condition 3**: d AND f → true AND true = true

3. **Map condition to hotel**:
   - Based on **HT-ht01-h09**, when d (arrival after 22:00) and f (≥2 travelers) are true, **Qinglan Hotel** is selected (as in HT-ht01-h09 when b, c, and d were true, but here b is false, but d and f are true).

4. **Select hotel**:
   - The first true condition (d AND f) maps to **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated in strict order (a → f) as defined by the task structure.
- Default hotel selection should only occur when all three conditions are explicitly false.
- Ensure accurate mapping of trip facts to conditions (e.g., arrival time to d, train type to b).
- If condition mappings are unclear, use historical feedback (e.g., HT-ht01-h03 rules out Hechuan when b AND c are true).

Current observations and environment feedback always override this skill.