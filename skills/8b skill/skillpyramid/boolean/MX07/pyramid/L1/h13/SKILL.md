---
name: evaluate-email-priority
description: |
  Determines email priority by evaluating urgent requests, service failures, and other factors using atomic skills
---

### Purpose
Determines email priority by evaluating urgent requests, service failures, and other factors using atomic skills.

### When to Use
- When assessing email priority according to organizational policies
- When evaluating emails with potential urgent requests or service issues

### Inputs / Expected Context
- Complete email content
- Organizational priority rules
- Context about customer impact and service status

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request | provides: P0 trigger]
2. If urgent request detected (P0), assign priority P0
3. Else, check if service failure (a) → assign P0
4. Else, check if customer affected (b) or no workaround (c) → assign P1
5. Else, check for stated deadline (d) → assign P2
6. Else, default to P3

### Verification
- Confirm P0 assignment for emails with explicit urgent requests
- Validate P1 for business impact cases
- Ensure P2 for deadline-only emails
- Confirm P3 for non-urgent, non-impact emails

### Constraints / Guardrails
- Prioritizes urgent requests (f) over other factors
- Maintains original condition evaluation order
- Does not override service failures (a) or customer impact (b) when those conditions are evaluated first
- Requires standalone detect-explicit-urgent-request skill for P0 detection

### Output
- Priority level (P0-P3) based on email content and organizational rules
