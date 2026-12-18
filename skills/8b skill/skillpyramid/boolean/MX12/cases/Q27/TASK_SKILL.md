# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender authority under organizational policy.

## Possible Strategies
1. Check for P0 conditions: (Service failure + customer impact) OR no workaround
2. If P0 not met, check for P1 conditions: executive sender OR explicit urgent request
3. If P1 not met, check for P2 condition: stated deadline
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use shared condition evaluation for P0 checks via evaluate-condition-1
- Prioritize P0 over deadlines/urgency when (a AND b) OR c is true
- Executive senders (e) and urgent requests (f) trigger P1 only if P0 conditions are unmet
- Deadlines (d) determine P2 only when higher-priority conditions are not met

## Execution Checklist
1. Check if (service failure AND customer impact) OR no workaround:
   - Email states "internal processing service has failed" (a)
   - Customer's work is blocked (b)
   - "No workaround available" (c)
   - → (a AND b) OR c is true → Assign **P0**
2. If P0 not triggered, check for executive sender (e) or urgent request (f):
   - Sender is Chief Operating Officer (e)
   - "Please follow up on the usual schedule" indicates no explicit urgent request (f)
   - → e is true but P0 already triggered
3. If P1 not met, check for stated deadline (d):
   - "delivery must be completed by 09:00 on November 10" (d)
   - But P0 already applies
4. Default to P3 only if all conditions fail

## Cautions
- P0 takes precedence over deadlines (d) and urgency (f)
- Executive sender (e) alone does not override P0
- "Follow usual schedule" negates explicit urgent request (f)
- Ensure (a AND b) OR c is evaluated before considering d/e/f

Current observations and environment feedback always override this skill.