# Hotel Selection Based on Ordered Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel by evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection.

## Possible Strategies
Evaluate conditions in the strict order of a → b → c. Use the first true condition to select the hotel. If all are false, use the default. Specific hotel mappings are defined in lower-level skills based on condition triggers.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Provides the ordered conditional evaluation framework.
- **HT-ht04-h05**: Demonstrates that when conditions a (meeting before 09:00), b (train arrival), and d (arrival after 22:00) are true, the correct hotel may be Qinglan Hotel.
- **HT-ht04-h03**: Shows that when b (train) and c (≥3 nights) are true, the hotel is mapped to Songting Hotel.
- **HT-ht04-h09**: Indicates that when a (meeting before 09:00), b (train), and d (arrival after 22:00) are true, Yunbo Hotel is not the correct choice, suggesting the default or another condition may apply.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting time, travel method, stay duration, visit status, and group size.
2. **Map facts to conditions**:
   - a: Meeting starts before 09:00 on the morning after check-in.
   - b: Final intercity leg is a train.
   - c: Booking covers ≥3 consecutive nights.
3. **Evaluate conditions in order**:
   - If **a** is true (e.g., meeting at 08:20), select the hotel mapped to condition a.
   - If **a** is false, evaluate **b** (e.g., train arrival).
   - If **b** is false, evaluate **c** (e.g., 5 consecutive nights).
   - If all are false, apply the default hotel.
4. **Select the hotel**:
   - Based on the first true condition or default.

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c).
- Specific hotel mappings for each condition are defined in lower-level skills (e.g., Qinglan for a, Songting for b+c).
- Default hotel is only applied when all three conditions are explicitly false.
- Local time zones and date transitions must be considered for arrival and meeting times.

Current observations and environment feedback always override this skill.