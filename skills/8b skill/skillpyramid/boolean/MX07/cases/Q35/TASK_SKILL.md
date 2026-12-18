# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority according to organizational policies by checking for explicit urgent requests, service failures, and other factors.

## Possible Strategies
1. Check for explicit urgent request indicators (fact f) first
2. If present, assign P0 priority immediately
3. If no urgent request, evaluate service failure (a), business impact (b), and deadline (d)
4. Use default P3 if none of the conditions apply

## Retrieved Lessons
- Explicit urgent request indicators (fact f) always trigger P0 priority
- Service failures (a) and business impact (b) are evaluated only when f is absent
- Deadlines (d) determine P2 priority when no urgent request exists
- Executive senders (e) are secondary factors when no urgent request is present

## Execution Checklist
- Check if email contains explicit urgent request wording ("urgent", "immediately", "act now")
- If yes → Assign **P0** priority
- If no:
  - Check if service failure (a) is reported → Assign **P0**
  - Else check if customer business is affected (b) or no workaround (c) → Assign **P1**
  - Else check for stated deadline (d) → Assign **P2**
  - Else default to **P3**

## Cautions
- Explicit urgent request (f) always overrides other conditions
- Deadline (d) only matters if no urgent request is present
- Executive sender (e) is a secondary factor when no urgent request exists
- Ensure all conditions are evaluated in order (f > a > b > c > d > default)

Current observations and environment feedback always override this skill.