---
name: mx-mx07-h19
description: |
  Evaluates email priority using standardized conditions, prioritizing urgent requests via a dedicated detection skill.
---

### Purpose
Determines email priority by evaluating service failure, customer impact, deadlines, and urgent requests using a structured condition order.

### When to Use
- When assessing email priority based on predefined conditions
- When an explicit urgent request is detected via a dedicated skill

### Inputs / Expected Context
- Email content with service status, customer impact, deadlines, sender role, or urgent request indicators

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
   - If urgent request indicators are detected, assign priority P0.
2. Check if service failure (a) or customer impact (b) → P0.
3. Else, check if no workaround (c) or deadline (d) → P1.
4. Else, check if executive sender (e) or urgent request (f) → P2.
5. Default: P3.

### Verification
- Confirm presence of urgent request indicators triggers P0 via detect-explicit-urgent-request
- Validate condition order ensures P0 priority for service failures (a) or customer impact (b)
- Ensure P1 is assigned for no workaround (c) or deadline (d) when higher conditions fail
- Confirm P2 applies for executive senders (e) or urgent requests (f) when lower conditions fail

### Constraints / Guardrails
- URGENT REQUEST (f) detection via detect-explicit-urgent-request takes precedence
- Condition order enforces P0 > P1 > P2 > P3 hierarchy
- Does not override service failures (a) or customer impact (b) when evaluated first
- Maintains original logic for non-urgent cases

### Output
- Priority level P0 for service failures (a), customer impact (b), or urgent requests (f)
- Priority level P1 for no workaround (c) or deadline (d)
- Priority level P2 for executive senders (e)
- Default P3 for unresolved cases
