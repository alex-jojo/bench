# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and urgent requests according to organizational policy.

## Possible Strategies
1. Check if service failure (a) is reported
2. If not, check if (customer impact + no workaround) or deadline exists
3. If not, check if sender is executive or urgent request is present
4. Default to P3 if none apply

## Retrieved Lessons
- Use condition-evaluation-priority skill for standard priority mapping
- Prioritize service failures (P0) over other conditions
- Handle urgent requests (f) as P0 when explicitly stated
- Override default logic for deadline+urgent request co-occurrence

## Execution Checklist
- Check if service failure (a) is true: "internal processing service has failed"
- If false, check if (customer impact (b) ∧ no workaround (c)) ∨ deadline (d): "customer work unaffected" (b=false), "no workaround" (c=true), "no deadline" (d=false)
- If false, check if executive (e) or urgent request (f): "Project Specialist" (e=false), "follow usual schedule" (f=false)
- Default to P3 if all conditions are false

## Cautions
- Assumes standard condition ordering from condition-evaluation-priority
- Prioritize service failures (P0) even if customer impact is not present
- No deadline or urgent request overrides P0 for service failures
- Verify all conditions are evaluated in strict order

Current observations and environment feedback always override this skill.