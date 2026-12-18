# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a-f in sequence and applying the first true condition's mapping.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a) - **false** (meeting starts at 09:00)
2. Verify train arrival (condition b) - **true** (conventional passenger train)
3. Confirm three consecutive nights (condition c) - **true** (3 nights booked)
4. Check arrival time (condition d) - **true** (22:00 check-in)
5. First visit (condition e) - **true** (lead guest's first visit)
6. Group size (condition f) - **true** (2 travelers)

## Retrieved Lessons
- When **b** (train arrival) and **d** (arrival after 22:00) are true, **Yunbo Hotel** is selected (ht-ht05-h07).
- Conditions must be evaluated in order: a → b → c → d → e → f (condition-evaluation-process).

## Execution Checklist
- **Condition a**: False (meeting starts at 09:00)
- **Condition b**: True (train arrival) → Check if **d** (arrival after 22:00) is also true
- **Condition c**: True (3 consecutive nights) - but **b** is already true
- **Condition d**: True (22:00 arrival) - confirmed with **b**
- **Condition e** and **f**: True but not needed due to earlier true conditions

## Cautions
- Prioritize **b** (train arrival) over **d** (arrival time) due to condition order
- Ensure **Yunbo Hotel** is selected when both **b** and **d** are true
- Verify arrival time matches the 22:00 cutoff for **d**

Current observations and environment feedback always override this skill.