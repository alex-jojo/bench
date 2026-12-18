# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure impact, deadline urgency, and sender authority under organizational policy thresholds.

## Possible Strategies
1. Check for P0 conditions: (service failure with customer impact) OR (no workaround available)
2. If P0 not triggered, check for P1 conditions: (deadline AND executive sender) OR urgent request
3. If P1 not triggered, check for P2 conditions: deadline OR executive sender
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use evaluate-condition-1 for P0 checks: (a AND b) OR c
- Executive senders (e) and urgent requests (f) trigger P1 when P0 conditions fail
- Deadlines (d) override lower priorities only if higher conditions fail

## Execution Checklist
1. **Check P0 conditions**: 
   - Is there a service failure (a)? Yes
   - Is customer business affected (b)? No
   - Is there no workaround (c)? Yes
   - **P0 condition met (c is true)** → Assign P0

2. **Verify deadline/urgency**: 
   - Deadline stated (d)? Yes
   - Urgent request (f)? No
   - Executive sender (e)? Yes
   - **P0 already triggered, override not needed**

3. **Final Priority**: 
   - **Assign P0** due to no workaround (c) and service failure (a)

## Cautions
- Deadline urgency (d) only overrides lower priorities if higher conditions fail
- Executive sender (e) requires explicit urgent request (f) for P1
- Always prioritize P0 conditions over deadlines/urgency

Current observations and environment feedback always override this skill.