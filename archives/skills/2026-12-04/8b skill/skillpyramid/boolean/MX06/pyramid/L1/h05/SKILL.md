---
name: mx-mx06-h05
description: |
  Assigns P0 priority when no workaround is explicitly stated (fact `c`)
---

# No Workaround Priority Handler

## Purpose
Triggers P0 priority when email contains explicit statement of no workaround (fact `c`), delegating condition evaluation to the shared logic

## When to Use
- When email contains explicit statement of no workaround (fact `c`)
- As a specialized handler for condition `c` in the priority evaluation workflow

## Inputs / Expected Context
- c: Explicit statement that no workaround is available

## Workflow
[reuse skill: condition-evaluation-logic | when: c | provides: priority determination]

## Verification
- Confirm P0 is assigned when `c` is true
- Validate condition evaluation follows the shared priority logic
- Ensure proper delegation to the shared condition-evaluation skill

## Constraints / Guardrails
- Only applies when fact `c` is explicitly present
- Maintains strict condition evaluation order from the shared skill
- Does not override other conditions when `c` is true
- Requires proper context of fact `c` for correct priority assignment

## Output
- P0 priority assignment when no workaround is explicitly stated
