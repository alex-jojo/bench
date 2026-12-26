# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on a company's travel policy, evaluating conditions in strict sequence (a → b → c → d → e → f).

## Possible Strategies
Evaluate the six conditions in order, using the first true condition to determine the hotel selection. If all conditions are false, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht12-h10**: When condition a (early meeting) is true, Hechuan Hotel is excluded.
- **HT-ht12-h14**: Conditions c (3-night stay), d (late arrival), and e (first visit) influence hotel selection.
- **ht-evaluate-conditions-in-order**: Conditions must be evaluated in strict sequence (a → b → c → d → e → f).

## Execution Checklist
1. **Parse trip details**:
   - Check if the first meeting starts strictly before 09:00 on the morning after check-in (condition a).
   - Determine if the lead guest's final intercity leg is a train (condition b).
   - Verify if the booking covers at least three consecutive nights (condition c).
   - Confirm if the hotel arrival is at or after 22:00 on the check-in date (condition d).
   - Check if this is the lead guest's first visit to the destination (condition e).
   - Ensure at least two people are on the trip (condition f).

2. **Evaluate conditions in order**:
   - If **a is true**, select **Songting Hotel** (per HT-ht12-h12/HT-ht12-h20).
   - If **a is false**, check **b** (train arrival). If **b is true**, select **Yunbo Hotel** (assumed mapping based on condition logic).
   - If **b is false**, check **c** (3-night stay). If **c is true**, select **Hechuan Hotel** (per HT-ht12-h14).
   - If **c is false**, check **d** (late arrival). If **d is true**, select **Hechuan Hotel** (assumed mapping based on condition logic).
   - If **d is false**, check **e** (first visit). If **e is true**, select **Yunbo Hotel** (assumed mapping).
   - If **e is false**, check **f** (group travel). If **f is true**, select **Songting Hotel** (assumed mapping).
   - If **all conditions are false**, select **Qinglan Hotel** (default).

3. **Finalize selection**:
   - Ensure the selected hotel aligns with the first true condition and the company's travel policy.

## Cautions
- **Arrival time comparisons**: Always use local time for conditions (a and d).
- **Intercity travel type**: Ensure condition b correctly identifies trains (not buses, flights, or cars).
- **Consecutive nights**: Verify condition c counts exactly three consecutive nights (not total nights).
- **First-time visit**: Confirm condition e is based on the lead guest's prior travel history.
- **Group travel**: Ensure condition f includes the lead guest in the count of travelers.

Current observations and environment feedback always override this skill.