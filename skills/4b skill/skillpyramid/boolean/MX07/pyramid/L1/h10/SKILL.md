---
name: MX-mx07-h10
description: |
  Determines email priority using the shared priority-determination logic when the customer's business is affected (condition **b** is true).
---

# MX-mx07-h10: Customer Impact Priority

## Purpose
Delegate priority determination to the shared priority-determination skill when the customer's business is affected.

## When to Use
- When assessing email urgency due to customer business impact
- When applying priority rules to support tickets with business disruption

## Inputs / Expected Context
- a: Service failure reported (true/false)
- b: Customer business affected (true/false)
- c: No workaround available (true/false)
- d: Deadline stated (true/false)
- e: Sender is executive (true/false)
- f: Urgent request explicitly made (true/false)

## Workflow
[reuse skill: priority-determination | when: customer's business is affected (b) | provides: priority level determination]

## Verification
- Confirm priority assignment matches the shared priority-determination logic
- Validate that conditions are evaluated in sequence (a → b → c → d → e → f)
- Ensure default P3 is applied when no conditions are met

## Constraints / Guardrails
- Delegates to priority-determination for consistent priority calculation
- Maintains original condition b precedence when a, c, d, e, f are false
- Does not override priority-determination's deadline and executive priority rules

## Output
Priority level (P0, P1, P2, or P3) based on the shared priority-determination logic
