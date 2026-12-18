# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority under the organization's policy by evaluating conditions in order: service failure with customer impact or no workaround (P0), then deadline or urgent request (P1), defaulting to P3.

## Possible Strategies
1. Check if (a AND b) OR c is true for P0 priority
2. If not, check if d (deadline) or f (urgent request) is true for P1
3. Default to P3 if all conditions are false

## Retrieved Lessons
- Use ((a AND b) OR c) for P0 first as per mx-mx12-h20
- Base P0 on service failure with customer impact or no workaround from evaluate-condition-1
- Override deadlines/urgent requests when higher priority conditions are met as in mx-mx12-h19

## Execution Checklist
- Check if service failure (a) and customer impact (b) are both true, or no workaround (c) is available
- If any of these conditions are met, assign P0
- If not, check if deadline (d) is stated or urgent request (f) is explicitly made
- If either d or f is true, assign P1
- If none of the conditions apply, default to P3

## Cautions
- Conditions must be evaluated in strict order: P0 > P1 > P3
- Deadline (d) only overrides lower priority conditions when higher priority conditions are not met
- Explicit urgent request (f) must be directly stated, not inferred from deadlines

Current observations and environment feedback always override this skill.