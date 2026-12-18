---
name: mx-mx09-h20
description: |
  Prioritize emails with service failure (a) or executive sender (e) using shared P0 logic. Evaluates remaining conditions if neither applies.
---

# MX-mx09-h20 Priority Evaluation

## Purpose
Determine email priority using shared executive/service failure P0 logic, then evaluate remaining conditions.

## When to Use
- Emails with service failure (a) or executive sender (e)
- Emails requiring fallback priority evaluation after P0 conditions

## Inputs / Expected Context
- Email content with service failure (a) or executive sender (e)
- Priority conditions (b, c, d, f) for fallback evaluation

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0]
2. If P0 not triggered, check if customer's business is affected (b) and no workaround exists (c) - assign P0 if both true
3. If no P0 conditions met, check for deadline (d) - assign P1 if true
4. If no urgent request (f) but work is blocked (b), assign P1
5. Default to P3 if none of the above conditions apply

## Verification
- Confirm P0 assignment when e or a is true via shared skill
- Validate P1 assignment for blocked work (b) with no workaround (c)
- Ensure P1 is applied for deadlines (d) without executive/service failure
- Confirm P3 as default when no conditions apply

## Constraints / Guardrails
- Prioritizes P0 conditions from shared skill over other factors
- Maintains original condition ordering for fallback evaluation
- Does not override explicit deadlines (d) or urgent requests (f) when applicable

## Output
- **P0** if executive sender (e) or service failure (a)
- **P1** for blocked work (b) with no workaround (c), or deadlines (d)
- **P3** as default when no conditions apply
