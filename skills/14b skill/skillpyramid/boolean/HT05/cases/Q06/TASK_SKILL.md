# Hotel Policy Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel (Songting, Yunbo, Hechuan, Qinglan) for a business trip based on hierarchical condition evaluation defined by the company's travel policy.

## Possible Strategies
1. Parse trip details to extract facts about arrival time, guest status, meeting schedule, travel method, party size, and stay duration.
2. Evaluate conditions in a predefined order (e.g., e > f > d) based on retrieved skill patterns.
3. Map the first true condition to its corresponding hotel, or apply the default (Songting Hotel) if no conditions are met.

## Retrieved Lessons
- hotel-selection-hierarchical-evaluation: Demonstrates sequential evaluation of conditions (a > b > c > d > e > f) with condition-to-hotel mappings.
- hotel-condition-evaluation-framework: Establishes methodology for evaluating conditions in a strict order with explicit hotel mappings.
- HT-ht05-h18: Shows that when condition **a** (early meeting) and **e** (first visit) are true, **Yunbo Hotel** is selected.
- HT-ht05-h07: Indicates that **e AND d** (first visit + late arrival) maps to **Hechuan Hotel**.
- HT-ht05-h20: Highlights that default hotel selection (Qinglan Hotel) may apply when conditions involving **b** (train arrival) and **e** (first visit) are false.

## Execution Checklist
1. **Extract Trip Facts**:
   - Arrival time: 20:40 on check-in date (d = false).
   - First visit: Yes (e = true).
   - Travel method: Flight (b = false).
   - Meeting time: 14:00 (a = false).
   - Party size: 3 travelers (f = true).
   - Stay duration: 1 night (c = false).

2. **Evaluate Conditions in Order**:
   - **Condition e (first visit)**: True.
   - **Condition f (party size ≥ 2)**: True.
   - **Condition d (arrival after 22:00)**: False.

3. **Map to Hotel**:
   - Based on HT-ht05-h18, when **e** is true and **a** is false, **Yunbo Hotel** is selected.
   - Since **e** is the first true condition, **Yunbo Hotel** is the appropriate choice.

## Cautions
- Conditions must be evaluated in strict order, with the first true condition determining the outcome.
- Default hotel selection (Songting Hotel) applies only when all conditions are false.
- Arrival time comparisons must use local time as specified in the task.
- Hotel mappings may vary by instance, so rely on explicit condition-to-hotel mappings from retrieved skills.

Current observations and environment feedback always override this skill.