---
name: MX-mx12-h09
description: |
  Determines email priority by delegating to a shared condition-evaluation skill when no workaround is available.
---

# MX-mx12-h09: No Workaround Priority

## Purpose
Delegates email priority determination to a shared condition-evaluation skill when no workaround is available, ensuring consistent prioritization across similar cases.

## When to Use
- Emails explicitly stating no workaround is available
- Cases where condition c (no workaround) is the first true priority condition
- Situations requiring adherence to shared priority evaluation logic

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: c | provides: priority determination]

## Verification
- Confirm the reuse reference is triggered only when c is true
- Validate priority assignment follows the shared condition evaluation order
- Ensure the original logic for condition c is preserved through delegation

## Constraints / Guardrails
- Reuse reference only activates when c is true
- Maintains original condition evaluation order from the shared skill
- Preserves all verification checks from the shared skill
- Does not override the original condition c logic

## Output
Priority level (P0, P1, P2, or P3) based on first true condition in the shared skill's evaluation sequence
