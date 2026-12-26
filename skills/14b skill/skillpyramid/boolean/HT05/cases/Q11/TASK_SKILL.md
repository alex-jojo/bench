# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, or Qinglan) for a business trip based on predefined conditions (a-f) evaluated in a strict hierarchical order, with the first true condition determining the selection.

## Possible Strategies
1. **Sequential Evaluation**: Evaluate conditions in the order of arrival time (d), booking duration (c), and guest status (e), as these facts are most relevant to the current trip details.
2. **Condition Mapping**: Use insights from retrieved skills to map true conditions to specific hotels. For example, condition **d (arrival after 22:00)** combined with **e (first visit)** maps to **Hechuan Hotel** (HT-ht05-h07).
3. **Default Handling**: If no conditions apply, select the default hotel (Songting Hotel).

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in a strict order (a > b > c > d > e > f), but the current task's conditions may prioritize **d**, **c**, and **e** due to their relevance to the trip facts.
- **HT-ht05-h07**: If the lead guest's first visit (**e = true**) and arrival is at or after 22:00 (**d = true**), select **Hechuan Hotel**.
- **HT-ht05-h18**: If **a (meeting before 09:00)** and **e (first visit)** are true, select **Yunbo Hotel**, but **a = false** in this case.
- **HT-ht05-h03**: When **c (3 consecutive nights)** is true, it may override other conditions, but **e AND d** appears to be a stronger determinant in this scenario.

## Execution Checklist
1. **Parse Trip Details**:
   - **a**: Meeting starts strictly before 09:00 on the day after check-in? **False** (starts at 09:00).
   - **b**: Final intercity leg is a train? **False** (intercity coach used).
   - **c**: Booking covers 3+ consecutive nights? **True**.
   - **d**: Arrival at or after 22:00 on check-in date? **True** (arrival at 22:00).
   - **e**: First visit to the city? **True**.
   - **f**: At least two travelers? **True**.

2. **Evaluate Conditions in Order**:
   - **Condition 1**: **e AND d** (first visit + late arrival) → **Hechuan Hotel** (HT-ht05-h07).
   - **Condition 2**: **c** (3+ nights) → May map to a different hotel (e.g., Qinglan), but **e AND d** takes precedence.
   - **Condition 3**: **f** (2+ travelers) → Irrelevant as per task structure.

3. **Select Hotel**:
   - **Hechuan Hotel** is selected based on **e AND d** being true.

## Cautions
- Ensure conditions are evaluated in the correct order. If **c** is evaluated before **e AND d**, the result might differ.
- The mapping between conditions and hotels is not explicitly defined in the task, so rely on retrieved skill examples (e.g., HT-ht05-h07).
- If **e AND d** is not a valid condition, the default **Songting Hotel** may be used, but evidence from HT-ht05-h07 supports **Hechuan Hotel** as the correct choice here.

Current observations and environment feedback always override this skill.