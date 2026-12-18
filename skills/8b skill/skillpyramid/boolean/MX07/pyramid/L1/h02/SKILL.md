---
name: mx-mx07-h02
description: |
  Determines email priority using urgent request detection and fallback conditions
---

### Purpose
Assigns P0 priority for explicit urgent requests, otherwise evaluates service failure, business impact, or no workaround.

### When to Use
- When assessing email priority with potential urgent requests
- When fallback conditions (service failure, business impact, no workaround) need evaluation

### Inputs / Expected Context
- Email content with potential urgent request indicators
- Email content with service failure, business impact, or no workaround indicators

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request | provides: P0 trigger]
2. If urgent request not detected, evaluate (a OR b OR c)
3. If (a OR b OR c) is true, assign P0
4. If no urgent request and (a OR b OR c) is false, evaluate d (deadline)
5. If d is true, assign P1
6. If e (executive) is true, assign P1
7. Default to P3

### Verification
- Confirm urgent request detection via keyword analysis
- Validate fallback condition evaluation order
- Ensure P0 is assigned for explicit urgent requests
- Confirm P1 assignment for deadlines or executives
- Verify P3 as default for non-urgent, non-impactful emails

### Constraints / Guardrails
- Prioritizes urgent requests over other conditions
- Maintains original fallback logic for non-urgent cases
- Does not override service failures (a) or customer impact (b) when evaluated first
- Standalone trigger for P0 via explicit urgent request (f)

### Output
- Priority level P0 for explicit urgent requests
- Priority level P1 for deadlines or executives
- Priority level P3 as default
