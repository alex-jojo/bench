---
name: mx-mx11-h08
description: |
  Determines priority based on executive sender (e) or urgent request (f) using reuse of executive-urgency-check
---

# Priority Determination for Executive Urgency

## Purpose
Identifies P2 priority when executive sender (e) or urgent request (f) conditions are met by reusing skill executive-urgency-check

## When to Use
- Email contains executive sender (e)
- Email explicitly requests urgent action (f)

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Priority determination context

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If higher-priority conditions (a, b, d) are present, defer to those
3. Default to P3 if no conditions apply

## Verification
- Confirm P2 priority when e or f is true
- Validate P3 default when no conditions apply
- Ensure proper delegation to shared skill

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Maintains original workflow structure while delegating specific logic
- Preserves original constraint about organizational overrides

## Output
Priority level P2 (when e/f true) or P3 (when no conditions apply)
