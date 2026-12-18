---
name: mx07-h05-priority
description: |
  Determines email priority using explicit urgent request detection (P0) and customer impact/deadline (P1)
---

### Purpose
Evaluates email priority by first checking for explicit urgent request indicators via the dedicated detection skill, then assessing customer impact and deadlines (P1).

### When to Use
- When determining priority for emails with potential urgent requests, customer impact, or deadlines

### Inputs / Expected Context
- Email content analysis results
- Priority conditions (a, b, c, d, e, f)

### Workflow
1. [reuse skill: detect-explicit-urgent-request | when: explicit urgent request (f) | provides: P0 trigger]
2. If urgent request detected (f = true), assign **P0** immediately
3. If no urgent request, check if customer's business is affected (b) or deadline (d) exists
4. If either b or d is true, assign **P1**
5. If neither b nor d is true, follow default priority logic

### Verification
- Confirm P0 is assigned when urgent request indicators are detected
- Validate P1 is assigned when b or d is true without f
- Ensure default logic applies when neither f, b, nor d is present

### Constraints / Guardrails
- Explicit urgent request detection (f) overrides all other conditions
- Customer impact (b) and deadlines (d) are evaluated only when f is false
- Maintains original priority logic for non-urgent emails

### Output
- Priority level (P0, P1, or default) based on email content analysis
