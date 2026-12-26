# Hotel Selection Based on Business Trip Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the company's travel policy conditions, which are evaluated in a specific order.

## Possible Strategies
1. Evaluate conditions in the sequence: a (meeting time), e AND d (first visit + late arrival), b (train arrival), c (3+ nights), then default.
2. Map the first true condition to the corresponding hotel using predefined rules.
3. Ensure all six facts are used exactly once across the conditions.

## Retrieved Lessons
- **HT-ht09-h20**: Select Hechuan Hotel when condition **d** (arrival after 22:00) is the first true condition.
- **evaluate-first-true-condition-for-hotel-selection**: Evaluate conditions in the order [a, e AND d, b, c, default] to determine the applicable hotel rule.
- **HT-ht09-h04**: Exclude Qinglan Hotel when **e AND d** is the first true condition.

## Execution Checklist
1. **Check condition a**: Is the meeting starting strictly before 09:00 on the morning after check-in? 
   - If **true**, select the hotel mapped to condition **a** (Hechuan Hotel per HT-ht09-h01).
2. If **a is false**, check **e AND d**:
   - Is this the lead guest's first visit (e) **and** arrival after 22:00 (d)?
   - If **true**, select a hotel that is **not Qinglan Hotel** (e.g., Yunbo Hotel or Hechuan Hotel).
3. If **e AND d is false**, check **b**:
   - Did the lead guest arrive by train (b)? 
   - If **true**, select Yunbo Hotel (HT-ht09-h12).
4. If **b is false**, check **c**:
   - Is the booking for 3+ consecutive nights (c)?
   - If **true**, select Qinglan Hotel.
5. If **all conditions are false**, use the default (Songting Hotel).

## Cautions
- Ensure the evaluation order is strictly followed: a → e AND d → b → c → default.
- Map conditions to hotels accurately: a → Hechuan, e AND d → exclude Qinglan, b → Yunbo, c → Qinglan, default → Songting.
- Verify that the lead guest's arrival method (coach → b = false) and visit status (not first → e = false) are correctly interpreted.
- Do not assume hotel mappings outside the defined rules (e.g., c → Qinglan).

Current observations and environment feedback always override this skill.