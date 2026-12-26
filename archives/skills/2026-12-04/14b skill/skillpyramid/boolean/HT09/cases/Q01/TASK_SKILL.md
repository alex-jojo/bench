# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on the company's travel policy conditions (a-f) evaluated in a predefined order.

## Possible Strategies
Evaluate conditions a through f in sequence, selecting the first applicable hotel based on the mapping defined in the task structure. If no conditions apply, use the default hotel.

## Retrieved Lessons
- HT-ht09-h07: Select Yunbo Hotel when condition **a** (early morning meeting) is true
- evaluate-conditions-select-hotel: Evaluate conditions in order (a → b → c → d → e → f) and select the first applicable hotel
- HT-ht09-h19: Consider first-visit status (e) for hotel selection

## Execution Checklist
1. **Check condition a**: Is the first meeting on the day after check-in strictly before 09:00? 
   - In this case: Yes (08:45 is before 09:00)
2. **If condition a is true**: Select **Yunbo Hotel** as per HT-ht09-h07
3. **If condition a is false**: Proceed to check condition b (intercity transport type)
   - In this case: Not applicable (condition a is true)
4. **If no conditions apply**: Use the default hotel (Qinglan Hotel)

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c → d → e → f)
- Verify arrival time cutoffs (22:00) for condition d
- Confirm transportation type affects condition b evaluation (flight = false, train = true)

Current observations and environment feedback always override this skill.