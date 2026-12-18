---
name: mx-mx07-h01
description: |
  Determines priority based on sender type and urgent request status, delegating urgent request checks to a specialized skill.
---

### Purpose
Assigns priority levels (P0-P3) based on sender type and urgent request status, using a dedicated skill to evaluate urgent requests.

### When to Use
- When evaluating email priority with potential executive involvement or urgent requests
- When the sender's status and request urgency need to be assessed

### Inputs / Expected Context
- Email content with sender information and request details
- Priority evaluation context from organizational policies

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If urgent request detected (P0), assign priority P0
3. Else, evaluate: (b AND c) OR e
4. If condition met, assign P1
5. Else, proceed to evaluate other priority conditions

### Verification
- Confirm P0 assignment when urgent request is detected
- Validate P1 assignment for executives without urgent requests
- Ensure proper fallback to other priority evaluation paths

### Constraints / Guardrails
- Only applies to emails with identifiable senders
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Dependent on detect-explicit-urgent-request for urgent request detection

### Output
- Priority level P0 when urgent request detected
- Priority level P1 for executives without urgent requests
- Fallback to other priority evaluation paths when applicable
