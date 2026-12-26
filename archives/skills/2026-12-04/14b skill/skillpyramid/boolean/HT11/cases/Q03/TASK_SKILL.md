# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel for a business trip by evaluating sequential conditions (a-f) based on the lead guest's travel context, with fallback to Qinglan Hotel if no conditions are met.

## Possible Strategies
Evaluate conditions in order of priority (a → f), applying the first true condition's hotel mapping. Use the default (Qinglan Hotel) if all conditions are false.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Sequential condition evaluation framework with Qinglan Hotel as the fallback.
- **HT-ht11-h09**: If conditions **a** (meeting before 09:00) and **d** (arrival ≥ 22:00) are both true, select **Yunbo Hotel**.
- **HT-ht11-h05**: When **a** is true and **c** is false, avoid **Hechuan Hotel** (mapping unclear, but not Hechuan).

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting time, intercity travel mode, stay duration, group size.
2. **Evaluate conditions in order**:
   - **a**: Is the first meeting strictly before 09:00 the day after check-in? (True in this case: 08:20)
   - **b**: Is the final intercity leg a train? (False: arrived by car)
   - **c**: Are there at least three consecutive nights? (False: 2 nights)
   - **d**: Is arrival at or after 22:00 on check-in date? (True: 23:10)
   - **e**: Is this the lead guest's first visit? (False: prior visit)
   - **f**: Are at least two people traveling? (True: 2 people)
3. **Apply first true condition**:
   - **a** is true → Use hotel mapped to **a**. However, **HT-ht11-h09** indicates that **a AND d** (both true here) maps to **Yunbo Hotel**.
   - If **a** alone maps to a hotel, use that. If ambiguous, prioritize **a AND d** (as in **HT-ht11-h09**) to select **Yunbo Hotel**.
4. **Fallback to default**:
   - Only if all conditions are false (not the case here).

## Cautions
- **Condition order matters**: Earlier conditions override later ones.
- **Ambiguous mappings**: If **a** alone is true, the hotel mapping may not be explicitly defined (but **a AND d** is explicitly mapped to Yunbo Hotel).
- **Verify arrival time cutoff**: 22:00 is the threshold for **d** (arrival at 23:10 is true).
- **Intercity travel mode**: **b** is false for car, so ignore **b** in this case.

Current observations and environment feedback always override this skill.