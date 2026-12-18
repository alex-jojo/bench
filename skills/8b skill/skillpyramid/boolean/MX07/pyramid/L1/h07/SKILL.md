---
name: mx-mx07-h07
description: |
  Determines email priority based on urgency and other factors, reusing urgent request detection.
---

### Purpose
Assigns email priority (P0-P3) by evaluating urgency, deadlines, and service impact, with specialized handling for explicit urgent requests.

### When to Use
- When evaluating email priority based on the shared task rules
- When an email contains an explicit urgent request (fact f)

### Inputs / Expected Context
- Email content with potential urgency indicators (f), deadlines (d), executive senders (e), or service failures (a)
- Task state including customer impact (b) and workaround availability (c)

### Workflow
1. Check for explicit urgent request (fact f) using dedicated detection:
   - [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
   - If urgent request detected (f = true), assign priority P0
2. If no urgent request, evaluate condition 1 (a OR b OR c):
   - If true, assign P0
3. If condition 1 false, evaluate condition 2 (d OR e OR f):
   - If true, assign P1
4. If all conditions false, default to P3

### Verification
- Confirm presence of explicit urgent request wording in the email
- Validate that P0 is assigned when urgent request (f) is detected
- Ensure other conditions (a, b, c, d, e) are evaluated in correct order

### Constraints / Guardrails
- Only applies to emails with explicit urgency (f) as defined in the shared part
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Maintains original priority logic for non-urgent cases

### Output
- Priority level P0 for explicit urgent requests (f)
- Priority level P1 for deadlines (d), executives (e), or implicit urgency
- Priority level P3 as default when no conditions apply
