---
name: priority-evaluator
description: |
  Determines email priority by checking service failure or urgent request using local detection logic
---

### Purpose
Identifies email priority based on service failure or explicit urgent request using local detection capabilities.

### When to Use
- When evaluating email priority according to organizational policies
- When the email reports a service failure (a = true)
- When checking for explicit urgent request indicators (f = true)

### Inputs / Expected Context
- Email content indicating service failure (a)
- Email content with potential urgent request indicators (f)
- Priority evaluation context from organizational policies

### Workflow
1. Check if the email reports a service failure (a = true). If yes, assign priority P0.
2. If a is false, check for explicit urgent request using [reuse skill: detect-explicit-urgent-request | when: f | provides: P0]. If detected, assign priority P0.
3. If both a and f are false, evaluate other conditions (e, d, b) as per standard priority logic.

### Verification
- Confirm P0 assignment when service failure (a) is present
- Validate P0 assignment when urgent request (f) is detected through reuse
- Ensure proper fallback to standard priority logic when neither a nor f is present

### Constraints / Guardrails
- Only applies to service failures (a) or explicit urgent requests (f)
- Does not override customer impact (b) or deadline conditions (d) when evaluated later
- Reuses local urgent request detection from detect-explicit-urgent-request skill

### Output
- Priority level P0 when service failure (a) or urgent request (f) is present
- Proceed to evaluate other conditions if neither a nor f is present
