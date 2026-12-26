# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## Possible Strategies
Check for service failure + business impact + no workaround (P0), then deadline + executive/urgent request (P1), then urgent request (P2), defaulting to P3 if none apply.

## Retrieved Lessons
- **email-priority-evaluation-logic** provides structured condition evaluation: Check (a AND b AND c) → P0; then (d AND e) OR (d AND f) → P1; then f → P2; default to P3.
- **MX-mx11-h07** confirms checking for usual schedule requests (f is false when "follow the usual schedule" is explicitly stated).
- **MX-mx11-h11** validates examining sender role (e is false for non-executive senders) and service status (a is false when service is normal).

## Execution Checklist
1. **Check for P0 conditions**: Confirm if (a = service failure) AND (b = business impact) AND (c = no workaround) are all true. If yes, assign **P0**.
2. **Check for P1 conditions**: If P0 is false, check if (d = deadline) AND (e = executive) OR (d = deadline) AND (f = urgent request). If yes, assign **P1**.
3. **Check for P2 conditions**: If P1 is false, check if (f = urgent request) is true. If yes, assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Strictly follow the condition evaluation order; do not skip or reorder checks.
- Do not assume urgency (f = true) from absence of explicit requests (e.g., "follow the usual schedule" explicitly makes f = false).
- Ensure each of the six facts (a-f) is uniquely mapped and not reused across conditions.
- If the sender is an executive (e = true), it only affects P1 and P2 conditions, not P0.

Current observations and environment feedback always override this skill.