# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy, using condition-based decision logic.

## Possible Strategies
Evaluate conditions a-f in sequence (a → b → c → d → e → f), selecting the first true condition's mapped hotel. Use default if all conditions are false.

## Retrieved Lessons
- HT-ht03-h12: Maps (c AND d) to Hechuan Hotel
- HT-ht03-h20: Maps (b AND c AND d) to Yunbo Hotel
- HT-ht03-h02: Maps d to Yunbo Hotel
- HT-ht03-h10: Maps (e AND d) to Songting Hotel
- condition-evaluation-for-hotel-selection: Evaluates conditions in sequence with default fallback

## Execution Checklist
1. Parse trip details to extract values for conditions a-f:
   - a: Meeting starts before 09:00 on morning after check-in
   - b: Final intercity leg is a train
   - c: Booking covers 3+ consecutive nights
   - d: Arrival at or after 22:00 on check-in date
   - e: First visit to destination
   - f: At least 2 travelers
2. Evaluate conditions in strict order (a → b → c → d → e → f)
3. If any condition is true, select the hotel mapped to that condition
4. If all conditions are false, apply the default hotel selection (Qinglan Hotel)

## Cautions
- Conditions must be evaluated in exact sequence (a → b → c → d → e → f)
- Default hotel (Qinglan Hotel) is used only when all conditions are false
- Ensure each of the six facts is used exactly once across the three conditions
- Arrival times must be interpreted in local destination time
- The default hotel is not explicitly defined in retrieved skills but inferred from available options

Current observations and environment feedback always override this skill.