# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, travel method, stay duration, and meeting schedule.

## Possible Strategies
Evaluate conditions a (meeting time), b (intercity transport), c (stay duration), and d (arrival time) in order. If any condition is true, select the corresponding hotel. Otherwise, use the default (Qinglan Hotel).

## Retrieved Lessons
- **Condition c (three consecutive nights):** When true, the hotel is Qinglan Hotel (HT-ht10-h07).
- **Condition b (train arrival):** When true, the hotel is not Qinglan Hotel (HT-ht10-h17).
- **Condition a (meeting before 09:00):** When true, the hotel is Yunbo Hotel (HT-ht10-h18).
- **Condition d (arrival after 22:00):** When true, the hotel is not Hechuan Hotel (HT-ht10-h15).

## Execution Checklist
1. **Check meeting time (a):** Is the meeting strictly before 09:00 on the morning after check-in?  
   - In this case, the meeting is at 09:30, so **a is false**.
2. **Check intercity transport (b):** Is the final leg a train?  
   - The transport is a flight, so **b is false**.
3. **Check stay duration (c):** Does the booking cover at least three consecutive nights?  
   - The stay is three nights, so **c is true**.
4. **Check arrival time (d):** Is the arrival at or after 22:00 on the check-in date?  
   - Arrival is at 23:00, so **d is true**.
5. **Check first visit (e):** Is this the lead guest's first visit?  
   - Yes, so **e is true**.
6. **Check group size (f):** Are at least two people on the trip?  
   - Only the lead guest is traveling, so **f is false**.

Since **c is true**, the hotel is determined by condition c. Based on HT-ht10-h07, the correct hotel is **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Confirm that the arrival time and method match the scenario.
- Verify that the stay duration and meeting time constraints are met.
- If all conditions are false, use the default (Qinglan Hotel).