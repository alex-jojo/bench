# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority levels (P0-P3) according to organizational policy rules that prioritize executive urgency, service failures with no workaround, and deadline presence.

## Possible Strategies
1. Check for executive-urgent condition (e AND f) first, which directly triggers P0 priority
2. If not applicable, evaluate service failure with no workaround (a AND c) for P0
3. Check for deadline presence (d) combined with urgency (f) for P1
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **executive-urgent-action-p0**: Assign P0 when the sender is an executive (e) and explicitly requests urgent action (f), overriding all other conditions
- **MX-mx03-h07**: Executive urgency takes precedence over all other conditions, including service failure and workaround availability
- **MX-mx03-h04**: No workaround (c) or executive urgency (e AND f) both trigger P0, but executive urgency has higher priority

## Execution Checklist
1. Verify if the sender is an executive (e) and explicitly requests urgent action (f)
   - If both true, assign P0 immediately (no further checks needed)
2. If e or f is false, check if service failure (a) and no workaround (c) are both true
   - If true, assign P0
3. If neither of the above applies, check if a deadline (d) is stated and urgency (f) is requested
   - If both true, assign P1
4. If none of the conditions apply, assign default priority P3

## Cautions
- Always check for executive urgency (e AND f) first as it overrides all other conditions
- A deadline (d) alone does not trigger P0 without additional factors
- No workaround (c) must be explicitly stated to trigger P0 in non-executive cases
- The absence of a deadline (d) does not automatically lower priority if other urgent conditions are met

Current observations and environment feedback always override this skill.