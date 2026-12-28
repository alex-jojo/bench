# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions in order, with specific rules for train arrivals and consecutive nights.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence.
2. If condition a is true, select Qinglan Hotel.
3. If condition b is true (train arrival), select Yunbo Hotel.
4. If condition c is true (three consecutive nights) and condition b is false, select Hechuan Hotel.
5. If all conditions are false, use the default (Songting Hotel).

## Retrieved Lessons
- **HT-ht01-h20**: Select Hechuan Hotel when condition c is true and condition b is false.
- **hotel-selection-train-arrival**: Select Yunbo Hotel when condition b is true.
- **HT-ht01-h03**: Select Yunbo Hotel when condition b is true (overrides other conditions).

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - If true, select **Qinglan Hotel**.
2. **Check condition b**: Is the final intercity leg a train?  
   - If true, select **Yunbo Hotel**.
3. **Check condition c**: Is the booking for at least three consecutive nights?  
   - If true and condition b is false, select **Hechuan Hotel**.
4. **Default**: If all conditions are false, select **Songting Hotel**.

## Cautions
- Conditions are evaluated in strict order: a → b → c.
- Ensure condition b (train arrival) is explicitly false for coach arrivals.
- Verify that all facts (a–f) are applied correctly.
- Use the default only if all three conditions (a, b, c) are false.