# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, urgent requests, and other organizational policies.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) - P0 if both true
2. Check for no workaround (c) - P2 if true
3. Check for deadline (d), executive sender (e), or urgent request (f) - P1 if any true
4. Default to P3 if none apply

## Retrieved Lessons
- Prioritize service failure/customer impact (a/b) over other factors
- Use executive (e) and deadline (d) as secondary determinants
- Apply P2 override for urgent requests (f) when conditions are met

## Execution Checklist
- Check if service failure (a) and customer impact (b) are confirmed → P0
- If not, check for no workaround (c) → P2
- If not, check for deadline (d), executive sender (e), or urgent request (f) → P1
- If none apply, default to P3

## Cautions
- Assumes email content accurately reflects service status and customer impact
- May misclassify if facts are ambiguous
- Urgent requests (f) override other conditions only when combined with deadline (d) per specific rules

Current observations and environment feedback always override this skill.