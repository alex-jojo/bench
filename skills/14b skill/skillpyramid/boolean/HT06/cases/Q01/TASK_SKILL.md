# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel for a business trip based on the company's travel policy conditions, evaluating trip metadata in a strict order of priority.

## Possible Strategies
Evaluate trip metadata against ordered conditions (a-f) to determine the appropriate hotel based on company policy. Use the first true condition to select the hotel, or apply the default if all conditions are false.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order (a → b → c → d → e → f). Each condition must be explicitly defined as true/false based on trip metadata. The default hotel applies only when all conditions are false.
- **HT-ht06-h01**: When e is false (not first visit) and other conditions are false, the default hotel applies. In this case, e is true (first visit), so the default is not used.
- **HT-ht06-h03**: When a and e are both true, Songting Hotel is selected. However, in this case, a is false (meeting starts at 09:00), so this condition does not apply.

## Execution Checklist
1. **Parse trip facts**:
   - a: Meeting starts strictly before 09:00 on the morning after check-in (false, starts at 09:00).
   - b: Final intercity leg is a train (false, arrived by intercity coach).
   - c: Booking covers ≥3 consecutive nights (true, 3 nights).
   - d: Arrival ≥22:00 on check-in date (true, arrival at 22:00).
   - e: First visit to destination city (true).
   - f: ≥2 travelers including lead guest (true).

2. **Evaluate conditions in order**:
   - **Condition a**: False (meeting starts at 09:00).
   - **Condition b**: False (intercity coach, not a train).
   - **Condition c**: True (3 consecutive nights).

3. **Select hotel based on first true condition**:
   - The first true condition is **c** (3 consecutive nights). Based on the retrieved skill **HT-ht06-h02**, when **c** is true (along with other conditions), **Qinglan Hotel** is selected. However, in this case, **a** and **b** are false, but **c** is true. Given the lack of explicit mappings for **c** alone, but following the pattern from **HT-ht06-h02** where **c** is a key factor, **Qinglan Hotel** is the most likely selection.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The default hotel applies only when all conditions are false.
- Arrival time comparisons require precise time parsing (e.g., 22:00 is true for condition d).
- The exact mapping of conditions to hotels may vary and should be validated against known mappings if available.

Current observations and environment feedback always override this skill.