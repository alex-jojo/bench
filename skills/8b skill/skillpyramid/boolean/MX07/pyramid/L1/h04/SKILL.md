---
name: mx-mx07-h04
description: |
  Determines priority based on urgency, deadlines, and customer impact with explicit urgent requests prioritized
---

### Purpose
Evaluates email priority using a structured condition order, prioritizing explicit urgent requests for P0.

### When to Use
- When assessing email priority with potential for urgent requests, deadlines, or customer impact

### Inputs / Expected Context
- Email content with potential urgency indicators, deadlines, or business impact
- Access to the detect-explicit-urgent-request skill for explicit urgent request detection

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request | provides: P0 trigger]
2. If urgent request detected (f = true), assign **P0** and stop evaluation
3. If no urgent request, check for stated deadline (d) and no workaround (c)
4. If both d and c are true, check if customer business is affected (b)
5. If b is false, assign **P2**
6. If b is true, assign **P1**
7. If no deadline or workaround, default to **P3**

### Verification
- Confirm P0 assignment for emails with explicit urgent requests
- Validate P2/P1/P3 assignments based on condition order when urgent request is absent
- Ensure no priority overrides occur beyond the explicit urgent request check

### Constraints / Guardrails
- Explicit urgent request (f) takes precedence over all other conditions
- Deadline (d) and no workaround (c) only trigger P2 when customer impact (b) is absent
- Maintains original condition order for non-urgent cases
- Does not override service failure (a) conditions in other skills

### Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation order
