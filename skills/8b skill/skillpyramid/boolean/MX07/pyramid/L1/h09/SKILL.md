---
name: mx-mx07-h09
description: |
  Prioritizes emails with explicit urgent requests (f) as P0, overriding other conditions. Evaluates service failure (a), business impact (b), and no workaround (c) only if f is absent.
---

### Purpose
Determines email priority by checking for explicit urgent requests (f) first, then evaluating secondary conditions (a, b, c) if needed.

### When to Use
- When assessing email priority under the organization's policy
- When the sender explicitly requests urgent or immediate action (fact f = true)

### Inputs / Expected Context
- Email content with explicit urgent request wording (e.g., "urgent", "immediately", "act now")
- Observations of service failure (a), business impact (b), or no workaround (c) if f is absent

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If f is not detected, evaluate service failure (a), business impact (b), and no workaround (c) in order
3. Assign priority based on the first true condition: a → P0, b → P1, c → P2
4. If no conditions are met, default to P3

### Verification
- Confirm presence of explicit urgent request wording in email (triggers P0)
- Validate secondary conditions (a, b, c) are evaluated only when f is absent
- Ensure priority aligns with organizational policy hierarchy (f > a > b > c)

### Constraints / Guardrails
- Explicit urgent request (f) always overrides other conditions
- Secondary conditions (a, b, c) are only evaluated when f is false
- Maintains original workflow structure while delegating urgent request detection to a reusable skill

### Output
- Priority level P0 if explicit urgent request (f) is present
- Priority level P0/P1/P2/P3 based on condition evaluation if f is absent
