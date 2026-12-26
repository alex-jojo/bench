# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## Possible Strategies
Evaluate conditions in the strict order a → b → c → d → e → f. Select the first matching hotel based on the mapping rules. If no conditions match, use the default hotel.

## Retrieved Lessons
- **HT-ht10-h02**: When condition **a** (meeting before 09:00) is true, select **Songting Hotel**.
- **condition-d-to-yunbo-hotel-mapping**: When condition **d** (arrival after 22:00) is true, select **Yunbo Hotel**.
- **HT-ht10-h07**: When conditions **c** (three consecutive nights) and **e** (first visit) are both true, select **Qinglan Hotel**.

## Execution Checklist
1. **Parse trip details**:
   - Check if the first meeting starts strictly before 09:00 (condition **a**).
   - Check if the lead guest arrives after 22:00 on the check-in date (condition **d**).
   - Confirm the number of consecutive nights (condition **c**).
   - Verify if the lead guest is visiting the city for the first time (condition **e**).
   - Ensure at least two people are on the trip (condition **f**).

2. **Evaluate conditions in order**:
   - If **a** is true (meeting before 09:00), select **Songting Hotel**.
   - If **a** is false but **d** is true (arrival after 22:00), select **Yunbo Hotel**.
   - If **c** and **e** are both true (three nights and first visit), select **Qinglan Hotel**.
   - If none of the above conditions are met, use the default hotel (Hechuan Hotel).

3. **Final selection**:
   - The first true condition determines the hotel. If all conditions are false, the default hotel is selected.

## Cautions
- **Strict condition order**: Conditions must be evaluated in the order a → b → c → d → e → f.
- **Arrival time interpretation**: Must be strictly local time.
- **Travel method classification**: Train arrivals (condition **b**) are critical for condition **b**.
- **Default hotel**: Only used when all conditions are explicitly false.

Current observations and environment feedback always override this skill.