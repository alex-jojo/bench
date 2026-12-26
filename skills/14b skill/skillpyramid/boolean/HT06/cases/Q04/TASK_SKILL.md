# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel-booking-policy: Select the correct contract hotel based on trip metadata and ordered condition evaluation.

## Possible Strategies
Evaluate conditions a-f in strict priority order (a → b → c → d → e → f). The first true condition determines the hotel. If all are false, use the default.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in sequence, with the first true condition dictating the hotel choice.
- **HT-ht06-h02**: When a (early meeting), b (train arrival), and c (≥3 nights) are all true, Qinglan Hotel is selected.
- **HT-ht06-h03**: If a (early meeting) and e (first visit) are true, Songting Hotel is selected, but e is false in this case.

## Execution Checklist
1. **Parse trip metadata**:
   - a = Meeting starts before 09:00 on the day after check-in (true: 08:20)
   - b = Final intercity leg is a train (true: intercity train)
   - c = ≥3 consecutive nights (true: 5 nights)
   - d = Arrival ≥22:00 on check-in date (true: 23:10)
   - e = First visit to city (false: has visited before)
   - f = ≥2 travelers (false: traveling alone)

2. **Evaluate conditions in order**:
   - **Condition a** is true (meeting at 08:20). However, retrieved skill HT-ht06-h02 explicitly states that when **a**, **b**, and **c** are all true, **Qinglan Hotel** is selected. This overrides the default mapping for a alone.
   - If **a** were the sole true condition, further analysis would be needed, but **b** and **c** are also true, and HT-ht06-h02 confirms this combination maps to Qinglan Hotel.

3. **Select hotel**:
   - Based on HT-ht06-h02, **Qinglan Hotel** is the correct choice when a, b, and c are true.

## Cautions
- Strictly follow the condition evaluation order (a → b → c → d → e → f).
- Default hotel is only used when all conditions are false.
- Interpreting "intercity train" as true for condition b requires exact matching to the trip description.
- Ensure that retrieved skill mappings (e.g., HT-ht06-h02) are applied when their specific conditions are met.

Current observations and environment feedback always override this skill.