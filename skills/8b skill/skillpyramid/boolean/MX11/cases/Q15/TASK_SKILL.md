# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on email content using a structured decision framework.

## Possible Strategies
1. **Check for executive sender (e) or urgent request (f)**: If either is true, prioritize as P0.
2. **Check for deadline (d)**: If a deadline is stated, prioritize as P1.
3. **Check for customer impact (b) or no workaround (c)**: If either is true, prioritize as P2.
4. **Default to P3**: If none of the above conditions are met.

## Retrieved Lessons
- **mx-priority-check**: Prioritize urgent requests (f) or executive senders (e) as P0.
- **priority-assessment**: No workaround (c) triggers P0, while deadlines (d) trigger P1.
- **mx-email-priority-check**: Executive urgency (e/f) triggers P2, but service failure (a) and customer impact (b) override this.

## Execution Checklist
- **Check if sender is executive (e) or urgent request (f)**: 
  - If true, assign **P0** (executive urgency overrides all other conditions).
- **If not, check for stated deadline (d)**: 
  - If true, assign **P1** (deadline is the next priority).
- **If not, check for customer impact (b) or no workaround (c)**: 
  - If either is true, assign **P2** (customer impact/workaround affects priority).
- **If none of the above**: 
  - Assign **P3** (default for non-urgent, non-impact emails).

## Cautions
- **Executive urgency (e/f)**: Always triggers P0, overriding deadlines (d) and customer impact (b).
- **No workaround (c)**: Triggers P0 if combined with deadline (d), but standalone c triggers P2.
- **Deadline (d)**: Only triggers P1 if no higher-priority conditions (e/f, a/b) are met.
- **Customer impact (b)**: Only triggers P2 if no higher-priority conditions (e/f, a) are met.

Current observations and environment feedback always override this skill.