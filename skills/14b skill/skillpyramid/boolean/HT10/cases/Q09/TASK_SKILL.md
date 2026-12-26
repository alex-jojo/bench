# Hotel Policy Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on six trip conditions (a-f) and company policy rules.

## Possible Strategies
Evaluate conditions a-f in order, using the first true condition to select a hotel. If all conditions are false, use the default hotel selection.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition d (arrival ≥22:00) to Yunbo Hotel
- **HT-HT10-H01 - Condition-A-Hechuan-Hotel-Selector**: Maps condition a (early meeting) to Hechuan Hotel
- **HT-ht10-h10**: Maps (a AND b AND c) to Qinglan Hotel

## Execution Checklist
1. Parse trip facts and map to conditions a-f:
   - a = Meeting starts before 09:00 on day after check-in
   - b = Final intercity leg is a train
   - c = Booking covers ≥3 consecutive nights
   - d = Arrival ≥22:00 on check-in date
   - e = First visit to destination
   - f = ≥2 people on trip

2. Evaluate conditions in order:
   - If **a** is true → Hechuan Hotel (but verify with feedback H05)
   - If **d** is true → Yunbo Hotel
   - If **(a AND b AND c)** is true → Qinglan Hotel

3. If all conditions a-f are false, use default hotel selection (Songting Hotel based on elimination).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Each fact (a-f) must be used exactly once across conditions
- Default hotel selection is ambiguous without explicit rules
- Feedback H05 explicitly rules out Hechuan Hotel for certain scenarios

Current observations and environment feedback always override this skill.