---
name: mx-priority-evaluation-framework
description: |
  A hierarchical system for determining email priority based on condition evaluation order
---

# Priority Evaluation Framework

## Purpose
Evaluate email priority by sequentially checking conditions: 1) Service failure + business impact + no workaround → P0; 2) Deadline + executive sender + urgent request → P1; 3) Default to P3.

## When to Use
When determining priority for customer emails based on predefined conditions (a-f).

## Inputs / Expected Context
Email content containing:
- Service failure status (a)
- Business impact status (b)
- Workaround availability (c)
- Deadline presence (d)
- Executive sender status (e)
- Urgent request status (f)

## Workflow
1. Check if a (service failure), b (business impact), and c (no workaround) are all true → assign P0
2. If not, check if d (deadline), e (executive sender), or f (urgent request) are true → assign P1
3. If none of the above conditions are met → assign default P3

## Verification
Confirm priority matches the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Lower priority conditions cannot override higher priority conditions
- Default P3 only applies when all conditions are false

## Output
Priority label (P0, P1, or P3) based on condition evaluation hierarchy
