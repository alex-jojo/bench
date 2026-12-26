# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using organizational rules based on service status, urgency, and sender role.

## Possible Strategies
1. Check for executive-urgent combinations (e AND f) first
2. Evaluate service/workaround status (a AND c)
3. Consider deadline and business impact (d AND b)
4. Default to P3 if none apply

## Retrieved Lessons
- Executive-urgent-action-p0: Assign P0 when e (executive) and f (urgent request) are both true
- MX-mx03-h07: Prioritize P0 for executive-urgent requests, otherwise check workaround availability and urgency
- MX-mx03-h04: P0 when no workaround is available (c) or when executive-urgent conditions apply
- MX-mx03-h01: P1 for executives without service failure/business impact conditions
- MX-mx03-h05: P1 for deadline + urgent request combinations
- MX-mx03-h11: P0 for service failure + no workaround when executive-urgent conditions apply

## Execution Checklist
1. [Check e (executive sender) and f (urgent request)] 
   - If true: Assign P0 immediately (executive-urgent-action-p0 rule)
2. [Check a (service failure) and c (no workaround)]
   - If true: Assign P0 (service failure with no workaround)
3. [Check d (deadline) and b (business impact)]
   - If true: Assign P1 (deadline with business impact)
4. [Default case]
   - If none apply: Assign P3 (default priority)

## Cautions
- Executive status (e) must be explicitly confirmed (Project Specialist ≠ Executive)
- Workaround availability (c) overrides business impact (b) unless deadline is present
- Urgent request (f) alone does not trigger P0 without executive sender (e)
- Default priority (P3) applies when no conditions match

Current observations and environment feedback always override this skill.