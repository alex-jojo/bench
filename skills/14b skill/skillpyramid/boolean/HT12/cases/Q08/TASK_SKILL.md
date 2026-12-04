# Hotel Selection Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel label by evaluating conditions a-f in priority order, with special handling for late arrivals, first-time visits, and train arrivals.

## Possible Strategies
1. Parse trip details into condition variables (a-f)
2. Evaluate conditions in priority order (a → b → c → d → e → f)
3. Map the first true condition to the corresponding hotel option
4. Apply exclusion rules for specific condition combinations (e.g., exclude Qinglan when d and e are true)

## Retrieved Lessons
- **HT-ht12-h14**: Exclude Qinglan Hotel when both d (late arrival) and e (first visit) are true.
- **HT-ht12-h13**: When b (train arrival) is true and a (early meeting) is false, map to Yunbo Hotel.
- **standardized-condition-evaluation**: Follow strict evaluation order (a → b → c → d → e → f) and apply the first true condition's mapping.

## Execution Checklist
1. **Parse Conditions**:
   - a = false (meeting starts at 09:00, which is not strictly before 09:00)
   - b = true (arriving by conventional passenger train)
   - c = true (booking for 3 consecutive nights)
   - d = true (arrival at 22:00 on check-in date)
   - e = true (first visit to the city)
   - f = true (2 travelers including lead guest)

2. **Evaluate Conditions in Order**:
   - Check condition **a**: false → proceed
   - Check condition **b**: true → stop evaluation

3. **Map to Hotel**:
   - Based on **HT-ht12-h13**, when **b = true** and **a = false**, the hotel is **Yunbo Hotel**.

4. **Apply Exclusion Rules**:
   - Check if **d = true** and **e = true** → Qinglan Hotel is excluded, but this does not override the mapping from **b**.

5. **Final Selection**:
   - The first true condition is **b**, which maps to **Yunbo Hotel**.

## Cautions
- Strictly follow the evaluation order (a → b → c → d → e → f).
- Ensure correct interpretation of time thresholds (e.g., 09:00 is false for condition a).
- Default hotel selection is only used when all conditions are false.
- Exclusion rules (e.g., Qinglan exclusion) do not override the first true condition mapping.

Current observations and environment feedback always override this skill.