# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on email content using a structured decision framework that evaluates service failure, customer impact, deadlines, executive urgency, and workaround availability.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) first as they trigger highest priority (P0)
2. Evaluate executive sender (e) or urgent request (f) for P2 priority
3. Check for deadlines (d) or workaround availability (c) for P1/P0
4. Default to P3 if no critical factors are present

## Retrieved Lessons
- Service failure (a) and customer impact (b) always trigger P0
- Executive sender (e) or urgent request (f) trigger P2 when a/b are false
- Deadline (d) or workaround availability (c) influence P1/P0 decisions
- Priority conditions must be evaluated in strict order: a → b → c → d → e → f

## Execution Checklist
- Check if email reports service failure (a): "internal processing service is running normally" → false
- Check if customer business is affected (b): "customer has confirmed their work is proceeding normally" → false
- Check if no workaround exists (c): "workaround is available" → false
- Check for stated deadline (d): "no agreed delivery date" → false
- Check if sender is executive (e): "Project Specialist" → false
- Check for urgent request (f): "follow up on usual schedule" → false
- Since all conditions are false, assign default priority P3

## Cautions
- Conditions must be evaluated in exact order: a → b → c → d → e → f
- Default P3 only when all conditions are false
- Sender role must be explicitly executive for condition e
- No workaround (c) only triggers P0 when combined with deadline (d)

Current observations and environment feedback always override this skill.