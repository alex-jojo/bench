---
name: mx-mx12-h03
description: |
  Determines email priority using a shared conditional logic skill for urgency assessment.
---

# MX-mx12-h03

## Purpose
Applies a standardized priority calculation based on email content triggers, delegating to a reusable condition evaluation skill.

## When to Use
- Emails requiring urgent priority determination
- Service failure reports with customer impact assessments
- Deadline scenarios with executive sender context

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]

## Verification
- Confirm reuse reference correctly delegates to determine-email-priority
- Validate priority calculation follows the shared condition order
- Ensure default P3 applies when no conditions are met

## Constraints / Guardrails
- Reuse reference must match the skill's exact condition parameters
- Original condition order (a → b+c → d+e+f → default) must be preserved
- No manual priority overrides allowed beyond the shared skill

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
