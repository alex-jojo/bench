---
name: mx-mx07-h12
description: |
  Evaluates email priority using explicit urgent request detection from dedicated skill
---

### Purpose
Determines email priority by first checking for explicit urgent request indicators using a dedicated detection skill.

### When to Use
- When evaluating email priority with potential urgent request (f) conditions
- When the sender explicitly requests urgent action (fact f = true)

### Inputs / Expected Context
- Email content with potential urgent request indicators
- Priority evaluation context with conditions a/b/c/d/e/f

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If urgent request (f) detected, assign P0 and exit
3. If no urgent request, check for service failure (a) or deadline (d)
4. If service failure (a) or deadline (d), assign P1
5. If customer impact (b) present, assign P2
6. If no critical conditions, assign P3

### Verification
- Confirm P0 assignment when explicit urgent request (f) is detected
- Validate P1/P2/P3 assignments for non-urgent cases
- Ensure reuse reference correctly triggers P0 for f = true

### Constraints / Guardrails
- Urgent request (f) takes precedence over other conditions
- Reuse reference ensures consistent P0 triggering for f = true
- Maintains original priority logic for non-urgent cases

### Output
- Priority level P0 when explicit urgent request (f) is present
- Priority levels P1/P2/P3 based on other conditions when f = false
