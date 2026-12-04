# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on sender role, urgency markers, and service impact conditions per organizational policy.

## Possible Strategies
1. Check if sender is an executive requesting urgent action (e AND f) → P0
2. If not, evaluate service failure/workaround status and deadline urgency
3. Default to P3 if no conditions apply

## Retrieved Lessons
- Executive urgency (e AND f) takes precedence over all other conditions
- Workaround availability (¬c) does not override executive urgency
- P0 is assigned when both e (executive) and f (urgent request) are explicitly true
- Deadline presence (d) influences lower priorities but doesn't override executive urgency

## Execution Checklist
1. Verify sender role (e) and explicit urgency request (f)
   - If both true → Assign P0 immediately
2. If not, check:
   - Service failure (a) and workaround status (c)
   - Customer impact (b) and deadline (d)
3. Default to P3 if no higher priority conditions apply

## Cautions
- Deadline presence (d) may influence lower priorities but doesn't override e+f for P0
- Workaround availability (c) only affects non-executive cases
- Always confirm explicit urgency request (f) in executive emails

Current observations and environment feedback always override this skill.