# Hotel Selection Based on Company Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the lead guest's travel itinerary and company policy conditions.

## Possible Strategies
Evaluate conditions in the order [a, e AND d, b, c, default] to determine which hotel applies. Use condition mappings from retrieved skills to select the appropriate hotel.

## Retrieved Lessons
- **HT-ht09-h20**: Select Hechuan Hotel when condition **d** (arrival after 22:00) is the first true condition.
- **HT-ht09-h04**: Exclude Qinglan Hotel when **e AND d** (first visit + late arrival) is the first true condition.
- **HT-ht09-h10**: Map conditions to hotels as: a → Songting, e AND d → Yunbo, b → Hechuan, c → Qinglan, default → Songting.

## Execution Checklist
1. Parse the trip details to determine truth values for conditions **a, b, c, d, e, f**:
   - **a**: Meeting starts before 09:00 on the morning after check-in (false: 09:30).
   - **b**: Lead guest arrives by train (false: flight + taxi).
   - **c**: Booking covers ≥3 consecutive nights (true: 3 nights).
   - **d**: Arrival at or after 22:00 on check-in date (true: 23:00).
   - **e**: First visit to destination (true).
   - **f**: At least two people on the trip (false: only lead guest).

2. Evaluate conditions in the order [a, e AND d, b, c, default]:
   - **a** is false.
   - **e AND d** is true (first visit + late arrival).
   - **b** is false.
   - **c** is true.
   - **default** is not used since **e AND d** is true.

3. Map the first true condition (**e AND d**) to the corresponding hotel:
   - According to **HT-ht09-h10**, **e AND d** maps to **Yunbo Hotel**.
   - **HT-ht09-h04** confirms Qinglan Hotel is excluded in this scenario, aligning with **HT-ht09-h10**'s mapping.

4. Final selection: **Yunbo Hotel**.

## Cautions
- Ensure the evaluation order [a, e AND d, b, c, default] is strictly followed.
- Verify that the hotel mapping aligns with the latest retrieved skills (e.g., **HT-ht09-h10**).
- Do not override condition logic with hardcoded hotel preferences.
- If **e AND d** is true, **Qinglan Hotel** is explicitly excluded per **HT-ht09-h04**.

Current observations and environment feedback always override this skill.