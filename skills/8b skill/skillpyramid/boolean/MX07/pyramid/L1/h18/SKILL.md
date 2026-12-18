---
name: mx-mx07-h18
description: |
  Determines priority based on customer impact, workarounds, and urgent requests
---

### Purpose
Evaluates email priority using customer impact, workarounds, and urgent requests, delegating urgent request checks to a specialized skill.

### When to Use
- When assessing email priority with conditions: customer impact (b), no workaround (c), deadline (d), executive sender (e), or urgent request (f)

### Inputs / Expected Context
- Email content with attributes: b (business impact), c (no workaround), d (deadline), e (executive), f (urgent request)

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: f = true | provides: P0 trigger]
2. If urgent request (f) is false:
   - Check if customer's work is blocked (b = true)
   - If b = true: Assign P1 (overrides c)
   - If b = false and c = true: Assign P2
   - If b = false and c = false: Assign P3

### Verification
- Confirm P0 when f = true via detect-explicit-urgent-request
- Validate P1 when b = true and f = false
- Ensure P2 when b = false and c = true
- Default to P3 for no critical conditions

### Constraints / Guardrails
- Urgent request (f) takes precedence over all other conditions
- Maintains original priority logic for non-urgent cases
- Delegates urgent request detection to specialized skill

### Output
- Priority level P0 (urgent request), P1 (customer impact), P2 (no workaround), or P3 (default)
