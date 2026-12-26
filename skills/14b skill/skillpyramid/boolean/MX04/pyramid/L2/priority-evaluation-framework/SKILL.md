---
name: priority-evaluation-framework
description: |
  Hierarchical email priority evaluation based on condition precedence
---

# Priority Evaluation Framework

## Purpose
Determine email priority by sequentially evaluating conditions: 1) Service failure + business impact + no workaround → P0; 2) Deadline + executive sender + urgent request → P1; 3) Default to P3.

## When to Use
When assessing urgency of customer emails using predefined condition hierarchy.

## Inputs / Expected Context
Email content with:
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
