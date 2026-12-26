# Hotel Selection Based on Ordered Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provide a generalized framework for selecting a contract hotel by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection.

## Possible Strategies
Evaluate conditions in the order a → b → c using trip facts. The first true condition determines the hotel selection. If all conditions are false, use the default.

## Retrieved Lessons
- hotel-selection-conditional-framework: Provides structure for conditional evaluation
- HT-ht04-abstract: Abstract framework for hotel selection
- HT-ht04-h05: Demonstrates fact parsing for hotel selection
- HT-ht04-h04: Shows that when a is true and c is true, Songting Hotel is incorrect
- HT-ht04-h17: Indicates that when a is true, Songting Hotel is not the correct choice

## Execution Checklist
1. **Parse trip details**:
   - Check if meeting starts before 09:00 on the morning after check-in (a)
   - Verify if final intercity leg is a train (b)
   - Confirm booking covers at least three consecutive nights (c)

2. **Evaluate conditions in order**:
   - If **a** is true (meeting at 08:59), select the hotel mapped to condition a (Qinglan Hotel based on HT-ht04-h05)
   - If **a** is false, check if **b** is true (train arrival) and select the hotel mapped to condition b
   - If **b** is false, check if **c** is true (3 nights) and select the hotel mapped to condition c
   - If all conditions are false, apply the default hotel (Hechuan Hotel)

3. **Map conditions to hotels**:
   - **a** (true): Qinglan Hotel (based on HT-ht04-h05)
   - **b** (train + 2+ travelers): Yunbo Hotel (inferred from HT-ht04-h04)
   - **c** (3+ nights): Songting Hotel (inferred from HT-ht04-h17)
   - **Default**: Hechuan Hotel

## Cautions
- Must ensure fact-to-condition mapping aligns with task rules
- Default hotel must be explicitly defined (Hechuan Hotel)
- Time comparisons require strict local time interpretation (e.g., 21:59 < 22:00)
- If multiple conditions are true, only the first evaluated (a → b → c) determines the hotel
- Avoid assuming hotel mappings without explicit feedback

Current observations and environment feedback always override this skill.