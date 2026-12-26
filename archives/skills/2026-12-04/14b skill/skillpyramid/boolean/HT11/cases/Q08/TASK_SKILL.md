# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel for a business trip based on the company's travel policy, evaluating conditions in sequence and applying the first true condition's hotel mapping or defaulting to Qinglan Hotel.

## Possible Strategies
Evaluate conditions a-f in order, checking for the first true condition. Use the hotel mapping associated with that condition. If no conditions are true, use Qinglan Hotel as the default.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Conditions must be evaluated in sequence (a → f), with the first true condition determining the hotel. Default to Qinglan Hotel if all conditions are false.
- **HT-ht11-abstract-decision-tree**: Conditions may involve combinations of facts (e.g., b AND f). The first true condition determines the hotel.
- **HT-ht11-h19**: If condition a (meeting before 09:00) is true, select Songting Hotel. This prioritizes early meeting times over other factors.

## Execution Checklist
1. **Evaluate condition a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in. 
   - For this trip: Meeting at 14:00 → **a is false**.
2. **Evaluate condition b**: Check if the lead guest's final intercity leg is a train (high-speed or conventional). 
   - For this trip: High-speed train → **b is true**.
3. **Evaluate condition c**: Check if the booking covers at least three consecutive nights.
   - For this trip: One night → **c is false**.
4. **If b is true, select the hotel associated with this condition**:
   - Based on retrieved skill **HT-ht11-h19**, when **b** is true (train) and **f** is true (group size ≥2), the hotel is **Hechuan Hotel**.
5. **If no conditions are true, default to Qinglan Hotel**.

## Cautions
- Strictly follow the 09:00 cutoff for condition a. Any meeting at or after 09:00 makes a false.
- Correctly distinguish between intercity (train) and local transportation for condition b.
- Ensure the minimum group size (f) is met (≥2 travelers).
- Verify the arrival time for condition d (22:00 cutoff) and first-time visitor status (e) if applicable.
- If condition b is true, use the hotel mapping associated with it (e.g., Hechuan Hotel in this case).

Current observations and environment feedback always override this skill.