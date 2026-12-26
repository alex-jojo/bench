# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditions a-f in sequence to select the correct hotel from four options based on the company's travel policy rules.

## Possible Strategies
1. Parse trip details for arrival time, meeting time, visit status, travel method, and group size
2. Evaluate conditions a-f in strict order (a → b → c → d → e → f)
3. Map the first true condition to the corresponding hotel option
4. Use the default hotel if all conditions are false

## Retrieved Lessons
- HT-ht03-h12: Hechuan Hotel when c (three+ nights) and d (arrival ≥22:00) are true
- HT-ht03-h20: Yunbo Hotel when b (train travel) is first true condition
- HT-ht03-h02: Maps d (arrival ≥22:00) to Yunbo Hotel
- HT-ht03-h10: Songting Hotel when e (first visit) and d (late arrival) are true
- HT-ht03-h09: Songting Hotel when condition a (early meeting) is first true

## Execution Checklist
1. **Check condition a** (meeting before 09:00 on morning after check-in):
   - Meeting at 08:45 → a = true
   - If true, select **Songting Hotel** (from HT-ht03-h09)

2. If a is false, **check condition b** (final intercity leg by train):
   - Travel method: flight (not train) → b = false

3. If b is false, **check condition c** (three+ consecutive nights):
   - Trip covers 4 nights → c = true
   - But since a was true, this condition is skipped

4. If c is false, **check condition d** (arrival ≥22:00 on check-in date):
   - Arrival at 00:20 (next day) → d = true
   - But since a was true, this condition is skipped

5. If d is false, **check condition e** (first visit to city):
   - First visit → e = true
   - But since a was true, this condition is skipped

6. If e is false, **check condition f** (group travel):
   - Only lead guest → f = false

7. If all conditions false, apply **default hotel** (not applicable here)

## Cautions
- Must strictly follow evaluation order (a → b → c → d → e → f)
- Travel method classification is critical (flight ≠ train)
- Default hotel selection only applies when all conditions are false
- Early conditions override later ones in the evaluation sequence

Current observations and environment feedback always override this skill.