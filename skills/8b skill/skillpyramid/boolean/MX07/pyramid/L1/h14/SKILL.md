---
name: mx-mx07-h14
description: |
  Determines priority based on urgent requests, customer impact, and other conditions.
---

### Purpose
Evaluates email priority using a structured condition-checking workflow, prioritizing urgent requests for P0.

### When to Use
- When assessing email priority based on service failures, customer impact, deadlines, or executive involvement

### Inputs / Expected Context
- Email content with potential urgent requests (f), service failures (a), customer impact (b), deadlines (d), or executive sender (e)

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: email contains urgent request indicators | provides: P0 trigger]
   - If urgent request (f) is detected, assign **P0** immediately
2. If no urgent request, check if customer's business is affected (b) AND no workaround is available (c)
   - If true, assign **P1**
3. Else, check if deadline (d) AND sender is executive (e)
   - If true, assign **P2**
4. Else, default to **P3**

### Verification
- Confirm P0 assignment when urgent request (f) is present
- Validate P1 when (b AND c) is true without urgent request
- Ensure P2 only when (d AND e) is true without urgent request
- Default to P3 for all other cases

### Constraints / Guardrails
- Urgent requests (f) always override other conditions
- (b AND c) takes precedence over (d AND e) when no urgent request
- Standalone trigger for P0 via explicit urgent request
- Does not override service failures (a) when evaluated first in policy
- Delegates urgent request detection to reusable skill `detect-explicit-urgent-request`

### Output
- Priority level determined by condition-checking workflow
