# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## Possible Strategies
Evaluate conditions in the strict order a → b → c → d → e → f. The first true condition determines the hotel selection. If no conditions are true, use the default hotel (Hechuan Hotel).

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: If arrival time is at or after 22:00 on the check-in date (d = true), select Yunbo Hotel.
- **HT-ht10-h07**: If the booking covers three consecutive nights (c = true) **and** it's the lead guest's first visit (e = true), select Qinglan Hotel.
- **HT-ht10-h02**: If the first meeting starts strictly before 09:00 on the morning after check-in (a = true), select Songting Hotel.

## Execution Checklist
1. **Parse Trip Facts**:
   - Check if the lead guest's first meeting starts before 09:00 (a = true).
   - Check if the final intercity leg is a train (b = true).
   - Check if the stay is at least three consecutive nights (c = true).
   - Check if arrival is at or after 22:00 on the check-in date (d = true).
   - Check if it's the lead guest's first visit (e = true).
   - Check if at least two people are traveling (f = true).

2. **Evaluate Conditions in Order**:
   - If **a** is true, select **Songting Hotel**.
   - If **b** is true, select **Hechuan Hotel** (no explicit mapping, default assumed).
   - If **c** is true, check if **e** is also true (both true → **Qinglan Hotel**).
   - If **d** is true, select **Yunbo Hotel**.
   - If **e** is true (and no prior conditions are true), select **Hechuan Hotel**.
   - If **f** is true (and no prior conditions are true), select **Hechuan Hotel**.
   - If none of the above conditions are true, use the **default hotel: Hechuan Hotel**.

3. **Apply Mappings**:
   - If **a** is true → **Songting Hotel**.
   - If **c** and **e** are true → **Qinglan Hotel**.
   - If **d** is true → **Yunbo Hotel**.
   - Otherwise → **Hechuan Hotel**.

## Cautions
- Conditions must be evaluated in the strict order a → b → c → d → e → f.
- The three conditions in each instance use distinct facts from the six available.
- Default hotel selection is required if all conditions are false.
- If **c** is true but **e** is not, the mapping for **c** alone is not explicitly defined in the retrieved skills.
- Ensure that no condition is evaluated beyond the first true one in the sequence.

Current observations and environment feedback always override this skill.