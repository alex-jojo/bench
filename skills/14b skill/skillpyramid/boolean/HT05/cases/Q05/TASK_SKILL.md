# Hotel Condition Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, Qinglan) based on hierarchical evaluation of conditions a-f, with each fact used exactly once across three ordered conditions.

## Possible Strategies
Evaluate conditions in strict priority order (a > b > c > d > e > f), using the six facts to determine which condition is first true. Map the first true condition to the corresponding hotel using predefined rules from retrieved skills.

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions are evaluated in strict order (a > b > c > d > e > f), with each condition mapping to a specific hotel.
- **HT-ht05-h07**: If e (first visit) and d (arrival after 22:00) are true, select Hechuan Hotel.
- **HT-ht05-h20**: When a (early meeting), c (3+ nights), and d (late arrival) are true, the default may be Qinglan Hotel.
- **HT-ht05-h18**: If a (early meeting) and e (first visit) are true, select Yunbo Hotel.

## Execution Checklist
1. **Parse Trip Details**: Extract facts a-f from the itinerary.
   - a: Meeting starts strictly before 09:00 on the morning after check-in (true: 08:20).
   - b: Final intercity leg is train (true: train arrival).
   - c: Booking covers 3+ consecutive nights (true: 5 nights).
   - d: Arrival at or after 22:00 on check-in date (true: 23:10).
   - e: First visit to the city (false: lead guest has visited before).
   - f: At least two people on the trip (true: 2 people).

2. **Evaluate Conditions in Order**:
   - **Condition a**: True (meeting at 08:20). If a maps to a hotel, select it.
   - **Condition b**: True (train arrival). If b maps to a hotel, select it.
   - **Condition c AND d**: True (3+ nights + late arrival). If this maps to a hotel, select it.

3. **Map to Hotel**:
   - Based on retrieved skills, **a** (early meeting) often maps to **Yunbo Hotel** (HT-ht05-h18), but **c AND d** (late arrival + 3+ nights) maps to **Hechuan Hotel** (HT-ht05-h07). Since **a** is evaluated first and is true, **Yunbo Hotel** is the likely selection.

4. **Default Handling**: If all conditions are false, select **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c > d > e > f).
- Verify hotel mappings are consistent with retrieved skills (e.g., a → Yunbo, c AND d → Hechuan).
- Default to Songting Hotel only when all conditions are false.
- Avoid assuming hotel mappings not explicitly stated in retrieved skills.

Current observations and environment feedback always override this skill.