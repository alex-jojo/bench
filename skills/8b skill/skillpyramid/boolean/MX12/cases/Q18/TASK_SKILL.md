# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role using organizational policy conditions.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) or no workaround (c) using evaluate-condition-1
2. If P0 conditions not met, check for deadline (d) or urgent request (f)
3. If executive sender (e) or urgent request (f), assign P1
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use ((a AND b) OR c) for P0 determination as per mx-mx12-h20
- Base P0 on service failure with customer impact or no workaround from evaluate-condition-1
- Consider executive sender (e) or urgent request (f) for P0 override as in mx-mx12-h07

## Execution Checklist
- Check if (a AND b) OR c is true: 
  - a = Service failure reported (yes)
  - b = Customer's business is affected (yes)
  - c = No workaround available (no)
  - (a AND b) is true → Assign P0
- Verify deadline (d) presence: 
  - d = Deadline stated (yes, November 10 at 09:00)
- Confirm executive sender (e) or urgent request (f): 
  - e = Sender is executive (no)
  - f = Explicit urgent request (no, "follow usual schedule")
- If all conditions false: Assign P3

## Cautions
- Deadlines (d) only override when earlier conditions are false
- Sender role (e) and urgent requests (f) are secondary to service failure impacts
- Ensure (a AND b) OR c is evaluated first in priority hierarchy

Current observations and environment feedback always override this skill.