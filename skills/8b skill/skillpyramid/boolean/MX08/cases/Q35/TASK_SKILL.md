# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by checking conditions in order of urgency: (1) explicit urgent request, (2) service failure with customer impact, (3) deadline existence. Assigns P0-P3 based on the first true condition.

## Possible Strategies
1. Check if sender explicitly requests urgent action (f)
2. Verify service failure with customer impact (a AND b)
3. Confirm deadline existence (d)
4. Default to P3 if none apply

## Retrieved Lessons
- Use the evaluate-priority-conditions skill's condition order: 
  1. Service failure (a) → P0
  2. Customer impact (b) AND no workaround (c) → P1
  3. Deadline (d) OR executive (e) OR urgent request (f) → P2
- Maintain strict condition evaluation order from mx08-h08-priority-eval
- Prioritize service failures (a) over all other conditions

## Execution Checklist
- Check if **service failure (a)** is true → Assign P0
- Else check if **customer impact (b) AND no workaround (c)** → Assign P1
- Else check if **deadline (d) OR executive (e) OR urgent request (f)** → Assign P2
- Default to P3 if all conditions are false

## Cautions
- Ensure strict condition order; avoid assuming urgency from deadlines alone
- Verify explicit urgent requests before deadline-based prioritization
- Service failures (a) always override other conditions for P0

Current observations and environment feedback always override this skill.