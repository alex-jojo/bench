# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's intercity travel mode (train) and trip conditions, following the company's travel policy.

## Possible Strategies
1. Check if the lead guest arrives by train (condition b). If true, delegate to the train-arrival-to-yunbo-hotel skill.
2. If train arrival is not the first true condition, evaluate other conditions (a, c, d, e, f) in sequence.
3. Use the default option if all conditions are false.

## Retrieved Lessons
- **Train arrival (b = true)**: Prioritize Yunbo Hotel per the validated rule (train-arrival-to-yunbo-hotel).
- **Condition order**: Evaluate a → b → c → d → e → f sequentially.
- **First true condition**: Use the corresponding hotel option (Yunbo for train arrival, Hechuan for first visit + late arrival, etc.).

## Execution Checklist
1. **Check condition b (train arrival)**:
   - The lead guest's intercity leg is a high-speed train → **b = true**.
   - Delegate to [reuse skill: train-arrival-to-yunbo-hotel | when: b = true | provides: Yunbo Hotel].
2. **Verify other conditions** (a, c, d, e, f):
   - **a**: Meeting at 14:00 (after 09:00) → **a = false**.
   - **c**: Booking covers one night → **c = false**.
   - **d**: Arrival at 00:20 (day after check-in) → **d = true** (arrival after 22:00 on check-in date).
   - **e**: Lead guest has visited before → **e = false**.
   - **f**: 3 travelers → **f = true**.
3. **Final decision**: Since **b = true**, select **Yunbo Hotel** as per the train-arrival-to-yunbo-hotel skill.

## Cautions
- Train arrival (b) takes precedence over other conditions.
- Ensure the lead guest's arrival time (00:20) meets the 22:00 cutoff for condition d, but this is overridden by condition b.
- If the trip had a different arrival mode (flight, bus), use the default logic for non-train arrivals.
- The one-night booking (c = false) does not affect the train-arrival rule.

## Reuse Plan
[reuse skill: train-arrival-to-yunbo-hotel | when: the workflow needs train-arrival-to-yunbo-hotel | provides: Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true), ensuring consistent application of the validated rule for train arrivals.]