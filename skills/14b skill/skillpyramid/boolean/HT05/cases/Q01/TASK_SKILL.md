# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on hierarchical condition evaluation of travel facts, including arrival time, guest history, meeting timing, and travel mode.

## Possible Strategies
Evaluate conditions in the order a > b > c > d > e > f. Apply the first true condition to select a hotel, defaulting to Songting Hotel if all conditions are false. Use condition-to-hotel mappings derived from historical examples and retrieved skills.

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in strict order (a > b > c > d > e > f), with the first true condition determining the hotel.
- **HT-ht05-h18**: When condition **a** (early meeting) is true and **e** (first visit) is false, **Yunbo Hotel** may be selected.
- **HT-ht05-h15**: When **a** is true, the correct hotel is not **Qinglan Hotel**.

## Execution Checklist
1. **Parse trip details**:
   - Check arrival time (20:40 on check-in date → condition **d** is false).
   - Verify lead guest's first visit (false).
   - Confirm travel mode (flight → condition **b** is false).
   - Count nights (1 night → condition **c** is false).
   - Check meeting time (08:45 → condition **a** is true).
   - Confirm number of travelers (1 person → condition **f** is false).

2. **Evaluate conditions in order**:
   - **a** is true (meeting before 09:00).
   - **b**, **c**, **d**, **e**, **f** are false.

3. **Select hotel**:
   - Since **a** is the first true condition, apply the hotel mapping for **a**.
   - Based on **HT-ht05-h18**, when **a** is true (even with **e** false), **Yunbo Hotel** may be the correct selection.

4. **Verify against constraints**:
   - Ensure conditions are evaluated in the correct order.
   - Confirm that **Yunbo Hotel** is not ruled out by other conditions (e.g., **HT-ht05-h15** excludes **Qinglan Hotel** when **a** is true).

## Cautions
- **Condition order is critical**; skipping or reordering may lead to incorrect selections.
- **Hotel mappings are not explicitly defined** in the task structure, requiring inference from historical examples.
- **Default (Songting Hotel)** is only used when all conditions are false.
- **Arrival time comparisons must use local destination time** (20:40 is explicitly local).

Current observations and environment feedback always override this skill.