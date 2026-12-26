# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the lead guest's travel itinerary and company policy conditions.

## Possible Strategies
Evaluate conditions in the specified order (a → b → c → d → e → f) and select the hotel based on the first true condition. If no conditions apply, use the default.

## Retrieved Lessons
- HT-ht09-h19: Select Yunbo Hotel if condition e (first visit) is true and conditions a-d are false.
- HT-ht09-h09: Select Hechuan Hotel if condition b (train arrival) and d (arrival after 22:00) are true.
- HT-ht09-h07: Select Yunbo Hotel if condition a (early meeting) is true and no higher-priority condition applies.

## Execution Checklist
1. Confirm the lead guest is visiting for the first time (condition e = true).
2. Check arrival method: flight/taxi (condition b = false).
3. Verify arrival time is 23:00 (condition d = true).
4. Confirm three-night stay (condition c = true).
5. Check meeting time: 09:30 (condition a = false).
6. Since condition a is false, check condition e (true) but note that condition d is also true, which invalidates HT-ht09-h19's requirement (a-d false).
7. No other condition maps to this scenario, so use the default hotel.

## Cautions
- Ensure conditions are evaluated in the correct priority order (a → b → c → d → e → f).
- Verify that condition mappings from retrieved skills are not applied when their prerequisites are not met (e.g., HT-ht09-h19 requires a-d to be false).
- The default hotel (Qinglan Hotel) is used when no conditions match.

Current observations and environment feedback always override this skill.