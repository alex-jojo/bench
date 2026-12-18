---
name: mx-mx07-h11
description: |
  Adjusts priority based on executive sender (e) or urgent request (f), delegating urgent request detection to a specialized skill.
---

### Purpose
Determines priority as P2 for executive senders (e) or P0 for explicit urgent requests (f), delegating urgent request detection to a dedicated skill.

### When to Use
- When the sender is an executive (e = true)
- When the email contains an explicit urgent request (f = true)

### Inputs / Expected Context
- Email content with sender role and urgency indicators
- Reuse of `detect-explicit-urgent-request` for explicit urgency detection

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If urgent request detected (f = true), assign P0 and skip further evaluation
3. If no urgent request, check if sender is an executive (e = true)
4. If executive sender (e = true), assign P2
5. If neither, evaluate remaining conditions (a, b, c, d) in order

### Verification
- Confirm P0 is assigned when urgent request (f) is detected via `detect-explicit-urgent-request`
- Ensure P2 is assigned to executive senders (e) when no urgent request is present
- Validate fallback evaluation of (a, b, c, d) when neither e nor f applies

### Constraints / Guardrails
- Only applies to emails with explicit urgency (f) or executive senders (e)
- Delegates urgent request detection to `detect-explicit-urgent-request` for consistency
- Maintains original priority hierarchy when neither e nor f applies

### Output
- Priority level P0 for explicit urgent requests (f)
- Priority level P2 for executive senders (e)
- Fallback evaluation of (a, b, c, d) for other cases
