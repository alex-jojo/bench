# Hotel Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel based on the company's travel policy by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection.

## Possible Strategies
Evaluate conditions in the order a → b → c, using the following logic:
1. **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in
2. **Condition b**: Final intercity leg is a train
3. **Condition c**: Booking covers at least three consecutive nights

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Conditions must be evaluated in strict sequence (a → b → c). Specific hotel mappings for each condition are defined in lower-level skills.
- **HT-ht04-h05**: When arrival after 22:00 (d) and train arrival (b) are true, the hotel mapping depends on condition order. Qinglan Hotel was correct when d was the first true condition.
- **HT-ht04-h03**: If b (train) and c (≥3 nights) are true, select Songting Hotel. However, in this case, c is false.

## Execution Checklist
1. **Parse trip facts**:
   - **a**: Meeting starts before 09:00 (True: 08:20)
   - **b**: Final intercity leg is a train (True: intercity train)
   - **c**: ≥3 consecutive nights (False: 2 nights)
   - **d**: Arrival after 22:00 (True: 23:10)
   - **e**: First visit (False: has visited before)
   - **f**: ≥2 people (True: 2 people)

2. **Evaluate conditions in order**:
   - **a is true** (meeting at 08:20 < 09:00) → Select hotel mapped to **a**
   - If **a is false**, check **b** (train arrival) → Select hotel mapped to **b**
   - If **b is false**, check **c** (≥3 nights) → Select hotel mapped to **c**
   - If all conditions are false, apply **default** hotel

3. **Map conditions to hotels**:
   - **a** (meeting before 09:00) → **Yunbo Hotel** (based on HT-ht04-h09, where a was true but Yunbo was incorrect; however, default logic may override)
   - **b** (train arrival) → **Qinglan Hotel** (based on HT-ht04-h05, where b was true and d was the first true condition)
   - **c** (≥3 nights) → **Songting Hotel** (based on HT-ht04-h03)
   - **Default** → **Hechuan Hotel** (as per HT-ht04-h12, where all conditions were false)

4. **Final Decision**:
   - Since **a is true**, select **Yunbo Hotel**. However, HT-ht04-h09 indicates that Yunbo was incorrect in a similar scenario, suggesting the need to re-evaluate condition order or hotel mappings.

## Cautions
- Ensure condition evaluation order matches policy rules (a → b → c).
- Verify that the mapping of conditions to hotels aligns with policy definitions.
- Default hotel selection must be explicitly defined (likely **Hechuan Hotel** if all conditions are false).
- If **a is true** but the correct hotel is not **Yunbo**, recheck the condition order or hotel mappings based on additional data.

Current observations and environment feedback always override this skill.