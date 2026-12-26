# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using the standardized logic from the determine-email-priority skill.

## Possible Strategies
1. Check if no workaround is available (c = true) → P2
2. Check if service failure (a = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. Default to P3 if none of the above apply

## Retrieved Lessons
- MX-mx12-h04: No workaround (c = true) → P2
- MX-mx12-h11: Service failure (a = true), deadline (d = true), executive (e = true) → P0
- MX-mx12-h13: Service failure (a = true), customer unaffected (b = false), executive (e = true) → P2

## Execution Checklist
- Check if no workaround is available (c = true): Yes
- Check if service failure (a = true): Yes
- Check if deadline (d = true), executive (e = true), and urgent (f = true): Yes
- Apply first true condition: c (no workaround) → P2

## Cautions
- Conditions must be evaluated in strict order
- Executive role (e) and urgent request (f) only affect priority if no higher-priority condition applies
- Deadline (d) overrides no-workaround (c) only when both are true and no higher-priority condition exists
- Default applies only when all conditions are false

Current observations and environment feedback always override this skill.