# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel (Songting, Yunbo, Hechuan, Qinglan) based on a hierarchical evaluation of conditions (a-f) derived from the lead guest's trip details.

## Possible Strategies
Evaluate conditions in the order: (e AND b) → (c AND d) → (f AND a). The first true condition determines the hotel. If all conditions are false, use the default (Songting Hotel).

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in strict order (a > b > c > d > e > f), but this instance uses a modified order of (e AND b) > (c AND d) > (f AND a).
- **HT-ht05-h18**: If a (meeting before 09:00) and e (first visit) are true, select Yunbo Hotel.
- **HT-ht05-h07**: If e (first visit) and d (arrival after 22:00) are true, select Hechuan Hotel.

## Execution Checklist
1. **Identify Trip Facts**:
   - e (first visit): TRUE
   - b (train arrival): TRUE
   - c (3+ nights): TRUE
   - d (arrival after 22:00): TRUE
   - f (≥2 travelers): TRUE
   - a (meeting before 09:00): FALSE

2. **Evaluate Conditions in Order**:
   - **Condition 1**: (e AND b) → TRUE (first visit + train arrival)
   - **Condition 2**: (c AND d) → TRUE (3+ nights + late arrival)
   - **Condition 3**: (f AND a) → FALSE (≥2 travelers but meeting at 09:00)

3. **Select Hotel**:
   - The first true condition is **(e AND b)**. 
   - **HT-ht05-h18** implies that **e (true)** and **b (train arrival)** likely map to **Yunbo Hotel** (as seen in trajectory H18 where a and e were true). However, **HT-ht05-h07** suggests **e AND d** (true) maps to **Hechuan Hotel**. 
   - Since **(e AND b)** is the first true condition and no explicit mapping exists, **Yunbo Hotel** is selected based on similar condition patterns in retrieved skills.

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that the mapping from conditions to hotels aligns with the retrieved skills.
- If ambiguity persists, default to **Songting Hotel** only when all conditions are false.

Current observations and environment feedback always override this skill.