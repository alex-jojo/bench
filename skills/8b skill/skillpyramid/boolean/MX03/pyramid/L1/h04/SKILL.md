---
name: mx-email-priority-assessment
description: |
  Evaluates email urgency based on condition-evaluation-priority logic
---

# MX Email Priority Assessment

## Purpose
Determines email priority by delegating condition evaluation to a standardized priority assessment skill.

## When to Use
When analyzing email urgency based on service failure, customer impact, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
[reuse skill: condition-evaluation-priority | when: email urgency evaluation | provides: priority level (P0-P3)]

## Verification
Confirm priority level matches the output of the condition-evaluation-priority skill based on input conditions.

## Constraints / Guardrails
- Must use the standardized condition-evaluation-priority skill for priority determination
- Inputs must be boolean values (true/false) for all condition factors
- No manual condition evaluation should occur in this skill

## Output
Priority level (P0, P1, P2, or P3) determined by the condition-evaluation-priority skill
