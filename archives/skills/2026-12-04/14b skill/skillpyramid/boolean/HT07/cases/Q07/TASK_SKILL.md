# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel based on the company's travel policy by evaluating three ordered conditions (a, b, c) and a default fallback. The conditions are derived from the itinerary details, including meeting times, travel mode, stay duration, arrival time, and visit status.

## Possible Strategies
Evaluate conditions in the following order:
1. **Condition a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in.
2. **Condition b**: Verify if the lead guest's final intercity leg is a train.
3. **Condition c**: Confirm if the booking covers at least three consecutive nights.
If all three conditions are false, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht07-h15**: Select Yunbo Hotel when condition c (≥3 nights) is true.
- **HT-ht07-h16**: Select Qinglan Hotel when condition c is true.
- **HT-ht07-h08**: Select Songting Hotel for early meetings (condition a).
- **HT-ht07-h05**: Select Songting Hotel when condition a is true.

## Execution Checklist
1. **Parse Itinerary Details**:
   - Lead guest is traveling alone for **5 consecutive nights** (condition c is true).
   - Arrival by **intercity train** (condition b is true).
   - Arrival time is **23:10** on the check-in date (condition d is true).
   - First meeting starts at **09:10** (condition a is false).
   - First visit to the city (condition e is true).
   - Traveling alone (condition f is false).

2. **Evaluate Conditions in Order**:
   - **Condition a**: False (meeting at 09:10).
   - **Condition b**: True (train arrival).
   - **Condition c**: True (5 consecutive nights).

3. **Select Hotel Based on First True Condition**:
   - **Condition b** is the first true condition (train arrival). However, no direct mapping for condition b in the retrieved skills.
   - **Condition c** is also true (3+ nights). Retrieved skills conflict on mapping (Yunbo vs. Qinglan).

4. **Fallback to Default**:
   - If no conditions are explicitly mapped, use the **default hotel (Qinglan Hotel)**.

## Cautions
- Conflicting skill mappings for condition c (Yunbo vs. Qinglan) require explicit rule prioritization.
- Ensure conditions are evaluated in strict order (a → b → c).
- The default hotel (Qinglan) is only used if all three conditions are false.
- Verify that no higher-priority conditions (d, e, f) override the selection.

Current observations and environment feedback always override this skill.