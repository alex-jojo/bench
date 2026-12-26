# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on organizational policy by evaluating service failure, customer impact, deadlines, sender authority, and urgent requests.

## Possible Strategies
1. Check if (a AND b) OR c → P0
2. If false, check if (d AND e) OR f → P1
3. If false, check if e OR f → P2
4. If all false, default to P3

## Retrieved Lessons
- Use strict condition evaluation order from condition-evaluation-logic
- Prioritize P0 for service failures affecting business with no workaround
- Assign P1 for executive requests with deadlines or explicit urgency
- Use P2 for executive senders or explicit urgent requests without higher conditions
- Default to P3 when no conditions apply

## Execution Checklist
- Verify service status (a): Email states "internal processing service is running normally" → **false**
- Check business impact (b): Customer work is "proceeding normally" → **false**
- Confirm workaround availability (c): "Workaround is available" → **false**
- Identify deadlines (d): No delivery date or deadline mentioned → **false**
- Detect executive sender (e): Sender is "Project Specialist" → **false**
- Check urgent requests (f): "Follow usual schedule" indicates no urgency → **false**
- Apply default P3 when all conditions are false

## Cautions
- Do not override condition evaluation order
- Ensure deadlines (d) and workarounds (c) are explicitly verified
- Avoid defaulting to P3 if urgent requests (f) are present unless all other conditions are unmet
- Priority mapping: P0 > P1 > P2 > P3

Current observations and environment feedback always override this skill.