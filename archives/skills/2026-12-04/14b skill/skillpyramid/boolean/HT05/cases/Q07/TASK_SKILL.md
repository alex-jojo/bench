# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on company policy conditions derived from trip details.

## Possible Strategies
Evaluate conditions in the strict order: a > c > d > e > b > f. The first true condition determines the hotel. If all are false, use the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Provides hierarchical evaluation of conditions a-f in strict order.
- **HT-ht05-h12**: Demonstrates that condition a (early meeting) and b (train arrival) can trigger specific hotels.
- **HT-ht05-h17**: Confirms that condition a (meeting before 09:00) maps to Yunbo Hotel when true.

## Execution Checklist
1. **Parse trip details**:
   - Check if meeting starts before 09:00 on the day after check-in (condition a).
   - Verify if stay covers 3+ consecutive nights (condition c).
   - Confirm arrival time ≥ 22:00 on check-in date (condition d).
   - Check if this is the lead guest's first visit (condition e).
   - Confirm final intercity leg is a train (condition b).
   - Verify at least two travelers (condition f).

2. **Evaluate conditions in order**:
   - If **a** is true (early meeting), select **Yunbo Hotel** (as per HT-ht05-h17).
   - If **c** is true (3+ nights) and **a** is false, select **Hechuan Hotel**.
   - If **e** is true (first visit) and earlier conditions are false, select **Songting Hotel**.
   - If all conditions are false, default to **Qinglan Hotel**.

3. **Final Decision**:
   - Use the first true condition's mapping.
   - Default to Qinglan if no conditions apply.

## Cautions
- Ensure conditions are evaluated strictly in the order a > c > d > e > b > f.
- Do not assume relationships between untested conditions (e.g., b and f may not trigger specific hotels).
- Default to Qinglan only when all conditions are explicitly false.

Current observations and environment feedback always override this skill.