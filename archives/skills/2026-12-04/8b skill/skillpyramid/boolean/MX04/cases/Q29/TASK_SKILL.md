# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure reports, business impact, deadlines, urgent requests, and sender role according to organizational policy.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority (P0)
2. Verify presence of stated deadline (d) - medium priority (P2)
3. Assess service failure with business impact and no workaround (a AND b AND c) - highest priority (P0)
4. Default to P3 if all conditions fail

## Retrieved Lessons
- When all three conditions (a, b, c) are true, prioritize P0 (MX-mx04-h02)
- Deadline (d) maps to P2 when other conditions fail (MX-mx04-h11)
- Urgent request (f) overrides other factors for P0 (MX-mx04-h06)
- Executive sender (e) and urgent request (f) may suggest higher urgency but are secondary to conditions a-c (MX-mx04-h04)
- Service failure (a) and customer impact (b) with no workaround (c) trigger P0 (MX-mx04-h02)

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "Please follow up on the usual schedule" indicates no urgent request (f = false)
- Verify presence of stated deadline (d): No delivery date or deadline mentioned (d = false)
- Assess service failure with business impact and no workaround (a AND b AND c): 
  - Service is normal (a = false)
  - Customer work unaffected (b = false)
  - Workaround available (c = false)
- Default priority (P3) applies when all conditions fail

## Cautions
- Condition order is critical - urgent requests (f) take precedence over deadlines (d)
- Default priority (P3) applies only when all conditions fail
- Ensure accurate detection of explicit urgent requests vs. standard schedules
- Avoid assuming deadlines always map to P2; verify context-specific priority rules

Current observations and environment feedback always override this skill.