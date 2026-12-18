---
name: mx-mx02-h11
description: |
  Determines email priority by reusing standardized condition-checking logic from condition-priority-evaluation
---

## Purpose
Evaluates email priority by reusing standardized condition-checking logic from condition-priority-evaluation.

## When to Use
- When determining urgency of emails with explicit urgent requests (fact f) or deadlines (fact d)

## Inputs / Expected Context
- Facts a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: condition-priority-evaluation | when: email priority evaluation | provides: standardized condition-checking]
2. Apply returned priority level to email classification

## Verification
- Confirm priority level matches condition-priority-evaluation's output
- Ensure conditions are evaluated in specified order

## Constraints / Guardrails
- Must use condition-priority-evaluation skill for condition checking
- Cannot reimplement condition evaluation logic locally

## Output
- Priority level P0, P1, P2, or P3 based on first true condition
