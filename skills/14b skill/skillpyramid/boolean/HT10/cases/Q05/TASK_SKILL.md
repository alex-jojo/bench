# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for business trips by evaluating three ordered conditions (a-f) and their combinations, using the first true condition to select a hotel. If all conditions are false, apply the default rule.

## Possible Strategies
1. Parse the trip details to extract facts (a-f)
2. Evaluate the three ordered conditions using the facts
3. Map the first true condition to its corresponding hotel
4. If all conditions are false, apply the default rule (fourth hotel)

## Retrieved Lessons
- HT-HT10-H01: When condition **a** (early meeting) is true, Hechuan Hotel is typically selected, but feedback H05 rules it out if **e** (first visit) is also true.
- HT-ht10-h19: When condition **d** (arrival ≥22:00) is true, Yunbo Hotel is selected, but this condition is false in this scenario.
- HT-ht10-h17: When **e** (first visit) and **f** (≥2 travelers) are true, the hotel is determined by a shared atomic skill, which historically mapped to Qinglan Hotel but was corrected.

## Execution Checklist
1. **Extract facts from the trip details:**
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in (true: 08:59)
   - **b**: Final intercity leg is a train (false: intercity coach)
   - **c**: Booking covers at least three consecutive nights (true: 3 nights)
   - **d**: Arrival ≥22:00 on check-in date (false: 21:59)
   - **e**: First visit to the destination (true)
   - **f**: At least two travelers (true)

2. **Evaluate conditions in order:**
   - **Condition 1**: **a** (true) → Typically maps to Hechuan Hotel, but feedback H05 rules it out if **e** is true (which it is).
   - **Condition 2**: **e AND f** (true) → Historically mapped to Qinglan Hotel but corrected. No explicit override, so use the shared skill's output.
   - **Condition 3**: **b AND c** (false: **b** is false)

3. **Select the hotel:**
   - Since **a** is true but ruled out, evaluate **e AND f** (true) → Select the hotel determined by the shared atomic skill (Qinglan Hotel, corrected from prior error).

4. **Apply default if all conditions are false:**
   - Not applicable here, as **e AND f** is true.

## Cautions
- Condition **a** may be ruled out by feedback H05 when **e** is true, even if **a** is true.
- The hotel for **e AND f** was historically Qinglan Hotel but may require verification for corrections.
- The default hotel (fourth option) is **Qinglan Hotel**, but this should only be used if all conditions are false.

Current observations and environment feedback always override this skill.