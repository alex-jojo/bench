---
name: MX-mx12-h12
description: |
  Correctly assigns email priority based on shared evaluation logic.
---

# MX-mx12-h12

## Purpose
Assigns the correct email priority (P1 in this case) by delegating to a standardized evaluation system.

## When to Use
- Emails where customer business impact is confirmed
- Cases where manual priority assessment is error-prone
- Situations requiring consistent condition evaluation

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: email priority evaluation | provides: priority assignment based on first true condition]

## Verification
- Confirm the reuse reference correctly delegates to the standardized evaluation system
- Validate that the priority assignment follows the defined condition order
- Ensure the correct priority (P1) is returned when conditions align with the shared logic

## Constraints / Guardrails
- Delegation to determine-email-priority must preserve condition evaluation order
- No manual overrides allowed in the delegated process
- Must respect the original skill's context of customer business impact

## Output
Priority level (P0, P1, P2, or P3) determined by the shared evaluation system
