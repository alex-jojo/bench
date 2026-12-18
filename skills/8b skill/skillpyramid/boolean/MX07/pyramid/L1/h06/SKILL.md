---
name: mx-mx07-h06
description: |
  Determines priority based on explicit urgent requests using detect-explicit-urgent-request for P0 trigger
---

### Purpose
Assigns priority levels based on explicit urgent requests (f) and deadlines (d), leveraging the detect-explicit-urgent-request skill for P0 detection.

### When to Use
- When evaluating email priority with potential explicit urgent requests (f) or deadlines (d)

### Inputs / Expected Context
- Email content with potential urgent request keywords or stated deadlines

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If urgent request detected (f = true), assign P0 and skip further checks
3. If no urgent request, check for deadline (d = true)
4. If deadline present, assign P2
5. If neither, evaluate remaining conditions (a, b, c) in order
6. Default to P3 if no conditions apply

### Verification
- Confirm P0 assignment when f is present
- Validate P2 when d is present but f is absent
- Ensure other conditions (a, b, c) are evaluated in sequence

### Constraints / Guardrails
- Prioritizes f over d in conflict scenarios
- Maintains original condition evaluation order for non-conflicting cases
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first

### Output
- Priority level P0 for explicit urgent requests (f)
- Priority level P2 for standalone deadlines (d)
- Default P3 for emails without urgent requests or deadlines
