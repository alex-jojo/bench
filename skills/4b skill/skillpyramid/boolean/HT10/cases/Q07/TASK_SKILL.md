# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to meeting schedules, travel method, stay duration, and arrival time.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If none are true, use the default. Conditions are:
- **a**: Meeting starts before 09:00 on the morning after check-in.
- **b**: Lead guest arrives by train (not car, flight, or bus).
- **c**: Booking covers at least three consecutive nights.

## Retrieved Lessons
- **HT-ht10-h18**: When a meeting is before 09:00 (condition a) and the lead guest is alone (f is false), the hotel is **Yunbo Hotel**.
- **HT-ht10-h17**: If the lead guest arrives by train (condition b), the hotel is **Yunbo Hotel**.
- **HT-ht10-h12**: If the lead guest arrives by train (condition b), the hotel is **Yunbo Hotel**.
- **HT-ht10-h08**: If condition a is true, the hotel is **Qinglan Hotel**.
- **HT-ht10-h14**: If condition a is true, the hotel is not **Hechuan Hotel**.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.
   - **Meeting at 09:10**: Condition a is **false**.
2. **Check condition b**: Lead guest arrives by train.
   - **Arrival by car**: Condition b is **false**.
3. **Check condition c**: Booking covers at least three nights.
   - **2 consecutive nights**: Condition c is **false**.
4. **Default**: All conditions are false. Use the default hotel.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).
- If the lead guest's arrival method or stay duration does not match the conditions, the default must be used.
- The default is the fourth option, which is not explicitly defined but must be chosen from the allowed labels.