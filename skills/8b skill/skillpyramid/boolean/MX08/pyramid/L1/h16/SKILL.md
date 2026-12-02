---
name: mx-mx08-h16
description: |
  Determines email priority using the evaluate-priority-conditions skill to assess service failure, customer impact, deadlines, and executive urgency
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by leveraging the shared prioritization logic to determine P0-P3 based on service failure, customer impact, deadlines, executive senders, and urgent requests.

## When to Use
- When determining priority for an email with known service failure status, customer impact, deadlines, or executive sender status.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: P0-P3 determination]
2. The evaluation follows the ordered conditions: 
   - If a (service failure) is true → P0
   - Else if b (customer impact) AND c (no workaround) → P1
   - Else if d (deadline) OR e (executive) OR f (urgent request) → P2
   - Default to P3 if all conditions are false

## Verification
- Confirm priority aligns with the first true condition in the ordered evaluation
- Validate P3 as default when no conditions are met

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
