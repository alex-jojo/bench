---
name: priority-assignment-framework
description: |
  Evaluates email content against a hierarchical priority rule set to determine urgency level.
---

# Priority Assignment Framework

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.

## When to Use
When assessing the urgency of an email containing service-related facts (a-f) to assign appropriate priority.

## Inputs / Expected Context
- Email content with potential service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgency request (f).

## Workflow
1. Evaluate condition (a AND b) → P0 if true.
2. If not, evaluate (c AND d) → P1 if true.
3. If not, evaluate (d OR f) → P2 if true.
4. Default to P3 if none apply.
5. Executive sender (e) and urgency (f) modify evaluations: e overrides lower conditions, f escalates urgency when applicable.

## Verification
Confirm priority matches the first true condition in the evaluation sequence, with executive sender (e) and urgency (f) influencing condition interpretation.

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence.
- Executive sender (e) and urgency (f) modify but do not override the primary condition hierarchy.
- Default to P3 only when no conditions are met.

## Output
Assigned priority level (P0-P3) based on the evaluation framework.
