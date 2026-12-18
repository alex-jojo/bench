---
name: mx-email-priority-check
description: |
  Determines email priority by checking service failure, customer impact, deadlines, and executive urgency using reusable components
---

# MX Email Priority Check

## Purpose
Evaluates email priority using a structured workflow that incorporates service impact, customer effect, deadlines, and executive urgency checks.

## When to Use
- Emails requiring priority classification based on organizational policies
- Scenarios where service failures, customer impact, or urgent requests need evaluation

## Inputs / Expected Context
- Service failure status (a)
- Customer impact (b)
- Deadline information (d)
- Sender role (e)
- Urgent request (f)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 trigger]
2. Check if service failure (a = true) and customer impact (b = true) → assign P0
3. Check if service failure (a = true) or customer impact (b = true) → assign P1
4. Check if deadline (d = true) → assign P1
5. If executive urgency or urgent request detected (from step 1) → assign P2
6. Default to P3 if no conditions met

## Verification
- Confirm P0 when a and b are true
- Validate P1 for a/b or d conditions
- Ensure P2 is assigned for executive urgency/urgent requests
- Default to P3 for non-urgent, non-impact emails

## Constraints / Guardrails
- Prioritizes service impact (a/b) over urgency (f) when both present
- Respects deadline (d) as overriding factor
- Does not override executive urgency (e) when it triggers P2
- Maintains P3 as default for non-urgent, non-impact emails

## Output
Priority level (P0-P3) based on email content and organizational policies
