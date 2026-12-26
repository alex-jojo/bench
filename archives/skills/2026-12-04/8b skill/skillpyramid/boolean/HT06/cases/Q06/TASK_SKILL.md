# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (meeting time), b (arrival method), c (nights), d (arrival time), e (first visit), and f (group size) in order. The first true condition determines the hotel selection.

## Possible Strategies
1. Evaluate conditions in the order: a → b → c → d → e → f.
2. Use the first true condition to select the corresponding hotel:
   - **Condition a (meeting before 09:00)**: Select Qinglan Hotel (HT-ht06-h20).
   - **Condition b (train arrival)**: Select Yunbo Hotel (HT-ht06-h11) or Qinglan Hotel (HT-ht06-h10/HT-ht06-h17).
   - **Condition c (three consecutive nights)**: Select Hechuan Hotel (ht-ht06-h14).
   - **Condition d (arrival after 22:00)**: Select Qinglan Hotel (HT-ht06-h20).
   - **Condition e (first visit)**: Select Hechuan Hotel (condition-evaluation-hechuan).
   - **Condition f (group size ≥ 2)**: No direct hotel mapping; use other conditions.
3. If all conditions are false, use the default option (not explicitly defined in this task).

## Retrieved Lessons
- **HT-ht06-h20**: Qinglan Hotel is selected when condition a (meeting before 09:00) or d (arrival after 22:00) is the first true condition.
- **HT-ht06-h11**: Yunbo Hotel is selected when condition b (train arrival) is the first true condition.
- **ht-ht06-h14**: Hechuan Hotel is selected when condition c (three consecutive nights) is the first true condition.
- **condition-evaluation-hechuan**: Hechuan Hotel is selected when condition e (first visit) is true and all prior conditions (a-d) are false.

## Execution Checklist
1. **Check condition a**: Is the meeting on the day after check-in strictly before 09:00?  
   - **Yes** (meeting at 08:20) → Select **Qinglan Hotel** (HT-ht06-h20).  
   - **No** → Proceed to condition b.
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **No** (arriving by car) → Proceed to condition c.
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **No** (2 nights) → Proceed to condition d.
4. **Check condition d**: Is the arrival time at or after 22:00 on the check-in date?  
   - **Yes** (23:10) → Select **Qinglan Hotel** (HT-ht06-h20).  
   - **No** → Proceed to condition e.
5. **Check condition e**: Is this the lead guest's first visit to the city?  
   - **No** (visited before) → Proceed to condition f.
6. **Check condition f**: Are at least two people on the trip?  
   - **Yes** (lead guest + colleague) → No direct hotel mapping; re-evaluate earlier conditions.

## Cautions
- **Condition order matters**: Even if multiple conditions are true, the first true condition in the sequence (a → b → c → d → e → f) determines the selection.
- **Arrival time cutoff**: Condition d depends on the local arrival time compared to 22:00 on the check-in date.
- **Group size and first visit**: These conditions (f and e) do not directly map to a hotel but may influence the evaluation of other conditions.
- **Default option**: Not explicitly defined in this task, but implied to be one of the four hotels if all conditions are false.

Current observations and environment feedback always override this skill.