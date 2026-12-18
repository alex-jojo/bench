---
name: mx-email-priority-check
description: |
  Determines email priority based on urgency, service impact, and business consequences
---

# Email Priority Evaluation

## Purpose
Assigns priority levels (P0-P3) based on email content using a structured evaluation process.

## When to Use
- Emails requiring priority classification based on content
- Scenarios needing systematic evaluation of service impact and urgency

## Inputs / Expected Context
- Email content analysis results
- Sender role identification
- Deadline information
- Workaround availability assessment

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2] 
   - If executive sender (e) or urgent request (f) detected, assign P2
2. If no match, evaluate service failure (a) - if true, assign P0
3. If no match, evaluate customer impact (b) - if true, assign P1
4. If no match, evaluate workaround availability (c) - if true, assign P2
5. If none match, default to P3

## Verification
- Confirm P2 when executive sender or urgent request present
- Validate P0 for service failures
- Ensure P1 for customer-impacting issues
- Confirm P3 for no matching conditions

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions
- Maintains original condition order for non-urgent emails
- Does not override explicit deadlines (d) when present

## Output
Priority level (P0-P3) based on email content analysis
