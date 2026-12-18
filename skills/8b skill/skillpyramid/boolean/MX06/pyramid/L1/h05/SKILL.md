---
name: mx-mx06-h05
description: |
  Assign P0 priority when no workaround (c) is explicitly stated, using shared priority logic.
---

# mx-mx06-h05: No Workaround Priority Rule

## Purpose
Assign **P0** priority when an email explicitly states no workaround (c) is available, using shared priority assignment logic.

## When to Use
- Emails containing explicit "no workaround available" (c = true)

## Inputs / Expected Context
- Email content explicitly stating "no workaround available" or similar indication of c = true

## Workflow
1. **Check for no workaround (c):** If the email explicitly states "no workaround available" or equivalent, [reuse skill: priority-assignment-service-failure | when: c | provides: priority assignment].
2. **Default:** If no workaround is stated, proceed to evaluate lower-priority conditions (e.g., deadlines, urgency).

## Verification
Confirm the email explicitly states "no workaround available" or similar indication of c = true. The shared skill should trigger P0 for this condition.

## Constraints / Guardrails
- **Only use the shared skill when c = true.**  
- Do not assign P0 if no workaround is implied but not explicitly stated.  

## Output
Priority **P0** for emails with explicit "no workaround available" (c), using shared priority logic.
