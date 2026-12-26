# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. Check if **(service failure AND business impact)** or **no workaround** is true. If true, assign **P0**.
2. If Condition 1 is false, check if **(deadline AND executive sender)** or **urgent request** is true. If true, assign **P1**.
3. If Conditions 1 and 2 are false, check if **executive sender** or **urgent request** is true. If true, assign **P2**.
4. If all conditions are false, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluator**: Prioritize based on the first true condition in order: (a OR b) → P0, (c OR d) → P1, (e OR f) → P2. Default to P3 if all conditions are false.

## Execution Checklist
- **Check Condition 1**: Is the email reporting a service failure (a) or does it indicate business impact (b)? If yes → **P0**.
- **Check Condition 2**: If Condition 1 is false, does the email mention a deadline (d) or is the sender an executive (e)? If yes → **P1**.
- **Check Condition 3**: If Conditions 1 and 2 are false, is the sender an executive (e) or is there an urgent request (f)? If yes → **P2**.
- **Default**: If all conditions are false, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (1 > 2 > 3). Deadline (d) and urgent request (f) do not override earlier conditions. Executive sender (e) only triggers if prior conditions are false.
- The sender's request to follow the usual schedule (even with a deadline) invalidates urgent request (f) unless explicitly stated as urgent.

Current observations and environment feedback always override this skill.