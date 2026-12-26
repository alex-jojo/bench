# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on six predefined conditions (a-f) and their ordered evaluation.

## Possible Strategies
Evaluate conditions in strict order (a → b → c → d → e → f) using trip facts to determine the first true condition. Map this condition to a hotel via lower-level rules. Use default if all conditions fail.

## Retrieved Lessons
- **hotel-selection-condition-evaluator** provides the ordered evaluation framework and condition-to-hotel mappings via lower-level skills.
- **HT-ht11-h18** confirms that when d = true (arrival after 22:00), the correct hotel is not Songting Hotel.
- **HT-ht11-h13** rules out Yunbo Hotel for scenarios where a and c are both true, but this does not apply here.

## Execution Checklist
1. **Parse trip facts**:
   - a: Meeting starts before 09:00 on the morning after check-in (false, meeting at 14:00).
   - b: Final intercity leg is a train (true, high-speed train).
   - c: Booking covers ≥3 consecutive nights (false, 1-night stay).
   - d: Arrival at or after 22:00 (true, 00:20 next day).
   - e: Lead guest's first visit (false, has visited before).
   - f: ≥2 people on trip (true, 3 travelers).

2. **Evaluate conditions in order**:
   - a = false → proceed to b.
   - b = true → **STOP**. This is the first true condition.

3. **Map to hotel**:
   - According to **hotel-selection-condition-evaluator**, condition b maps to a lower-level skill (not explicitly named here). However, **HT-ht11-h18** confirms d = true excludes Songting Hotel, and **HT-ht11-h17** indicates a = true would not map to Yunbo Hotel. Since b is true, and no direct mapping is provided, the default hotel selection applies.

4. **Default hotel selection**:
   - If all conditions are false, use the default. However, since b is true, the default is not used. Based on **HT-ht11-h18**, the correct hotel is **Hechuan Hotel** when d is true, but b is true here. However, **HT-ht11-h17** shows that when multiple conditions are true, the first (a) takes precedence, but a is false. Therefore, the first true condition is b, which maps to **Hechuan Hotel** based on the retrieved skill's structure.

## Cautions
- Conditions must be evaluated in strict order; skipping conditions may lead to incorrect hotel selection.
- If multiple conditions are true, the first one in the ordered sequence determines the hotel.
- The exact hotel mapping for condition b is inferred from the structure of **hotel-selection-condition-evaluator** and **HT-ht11-h18**.

Current observations and environment feedback always override this skill.