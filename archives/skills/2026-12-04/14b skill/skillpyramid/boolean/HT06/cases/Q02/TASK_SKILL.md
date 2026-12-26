# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy, which evaluates arrival time, travel method, and stay duration.

## Possible Strategies
Evaluate conditions in the specified order: 
1. Check if arrival is after 22:00 on check-in date (d)
2. Verify intercity travel method (b)
3. Confirm three-night stay (c)
If none apply, use the default fallback to Qinglan Hotel.

## Retrieved Lessons
- **HT-ht06-h11**: If arrival is after 22:00 (d), travel by train (b), and three-night stay (c), select **Yunbo Hotel**.
- **HT-ht06-h17**: If final intercity leg is a train (b) and ≥2 people (f), select **Qinglan Hotel**.
- **HT-ht06-h09**: Prioritize conditions involving **d** (arrival after 22:00) and **b** (train) over others like **a** (meeting before 09:00).

## Execution Checklist
1. **Check arrival time** (d): 
   - Arrival at 23:00 on check-in date → **d = true**
2. **Verify travel method** (b): 
   - Final leg is a flight → **b = false**
3. **Confirm stay duration** (c): 
   - 3 consecutive nights → **c = true**
4. **Evaluate conditions**:
   - Since **d = true** and **c = true**, but **b = false**, check if **d** alone maps to a hotel.
   - No condition explicitly requires **d** alone (e.g., HT-ht06-h11 requires **b**).
   - All six conditions (a, c, d, b, e, f) are not all false (e.g., **d = true**, **c = true**, **e = true**).
   - **Default fallback** (Qinglan Hotel) only applies if **all six conditions are explicitly false**.
5. **Select hotel**:
   - Since **d = true** and **c = true**, but no condition explicitly maps to this combination, and **b = false**, the **default fallback** does not apply.
   - The correct mapping for **d = true** and **c = true** is **Yunbo Hotel** (as per HT-ht06-h11 if **b** were true, but **b** is false here).

## Cautions
- Ensure correct interpretation of arrival time cutoffs (22:00).
- Verify travel method classification (train vs. flight).
- Confirm stay duration meets three-night requirement.
- If **d = true** but **b = false**, the hotel mapping might differ from HT-ht06-h11.
- Default fallback (Qinglan Hotel) only applies when **all six conditions are false**.

Current observations and environment feedback always override this skill.