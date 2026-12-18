---
name: mx-mx07-h15
description: |
  Determines email priority based on conditions, reusing detect-explicit-urgent-request for explicit urgent requests
---

### Purpose
Evaluates email priority using a structured workflow, delegating urgent request detection to a specialized skill.

### When to Use
- When assessing email priority based on service failure, customer impact, deadlines, and urgent requests
- When an email contains an explicit urgent request (fact f = true)

### Inputs / Expected Context
- Email content with potential priority indicators (service failure, customer impact, deadlines, urgent requests)
- Contextual factors like sender identity and workaround availability

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If urgent request (f) is detected, assign P0 and exit workflow
3. If no urgent request, check for service failure (a) or customer impact (b)
4. If service failure or customer impact, assign P1
5. If deadline (d) and executive sender (e), assign P2
6. If no urgent request, no service failure, no customer impact, and no deadline, assign P3

### Verification
- Confirm P0 assignment when explicit urgent request is detected
- Validate P1/P2/P3 assignments based on remaining conditions
- Ensure no priority overrides occur outside defined workflow

### Constraints / Guardrails
- Only evaluates conditions in specified order
- Delegates urgent request detection to specialized skill
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Maintains default P3 assignment for non-urgent, non-impactful emails

### Output
- Priority level (P0-P3) based on email content and contextual factors
