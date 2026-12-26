# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) in sequence to determine the correct hotel selection under company policy. Maps the first true condition to a specific hotel, with fallback to default if all conditions are false.

## Possible Strategies
1. Parse trip details into condition values (a-f)
2. Evaluate conditions in strict order: a → b → c → d → e → f
3. Map the first true condition to its corresponding hotel using company policy
4. If all conditions are false, apply default hotel selection

## Retrieved Lessons
- HT-ht03-h09: When condition a (early meeting) is first true, select Songting Hotel
- HT-ht03-h02: When condition d (arrival ≥22:00) is first true, select Yunbo Hotel
- HT-ht03-h12: When conditions c (3+ nights) AND d (arrival ≥22:00) are true, select Hechuan Hotel
- HT-ht03-h20: When condition b (train travel) is first true with c and d also true, select Yunbo Hotel
- condition-evaluation-for-hotel-selection: Conditions must be evaluated in strict order with no overrides

## Execution Checklist
1. Evaluate condition **a**: Meeting starts strictly before 09:00 on morning after check-in
   - True (08:20 meeting) → Select Songting Hotel
2. If **a** is false, evaluate **b**: Lead guest arrives by train (not car)
   - False (arrived by car) → Skip
3. If **b** is false, evaluate **c**: Booking covers ≥3 consecutive nights
   - False (only 2 nights) → Skip
4. If **c** is false, evaluate **d**: Arrival at or after 22:00 on check-in date
   - True (23:10 arrival) → Select Yunbo Hotel
5. If **d** is false, evaluate **e**: First visit to destination
   - False (returning visitor) → Skip
6. If **e** is false, evaluate **f**: At least 2 people on trip
   - True (lead guest + colleague) → Default hotel selection

## Cautions
- Must follow strict evaluation order (a → b → c → d → e → f)
- Arrival time comparisons require precise cutoff handling (22:00 threshold)
- Default hotel selection is not explicitly defined in this context
- Condition **b** is false for car travel (not train)
- Condition **c** requires at least 3 consecutive nights (not 2)

Current observations and environment feedback always override this skill.