---
name: mx-mx01-h19
description: |
  Specialized priority determination for emails with confirmed no workaround (fact `c`), delegating to the shared condition-evaluation logic
---

## Purpose
Sets priority to **P2** when no workaround (fact `c`) is explicitly stated, leveraging the shared condition-evaluation logic

## When to Use
- When assessing emails with confirmed no workaround (fact `c`)
- As a specialized case of the general condition-evaluation process

## Inputs / Expected Context
- Email content confirming fact `c` (no workaround available)
- Access to the condition-evaluation-priority skill for full condition analysis

## Workflow
1. Verify fact `c` is explicitly stated in the email
2. [reuse skill: condition-evaluation-priority | when: fact `c` is true | provides: full priority determination]

## Verification
- Confirm delegation to condition-evaluation-priority occurs when fact `c` is true
- Ensure priority evaluation follows the standardized condition order

## Constraints / Guardrails
- Only applicable when fact `c` is explicitly confirmed
- Must be used in conjunction with the full condition-evaluation process for complete accuracy

## Output
- Priority level determined by condition-evaluation-priority skill when fact `c` is true
