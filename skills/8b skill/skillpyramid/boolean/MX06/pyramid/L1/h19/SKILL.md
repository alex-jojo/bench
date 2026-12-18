---
name: mx-mx06-h19
description: |
  Determine priority for emails with no workaround when other priority conditions are unmet.
---

# Priority Assignment for No Workaround Scenario

## Purpose
Determine email priority by delegating to shared priority logic for service failure (a) or customer impact with no workaround (b AND c). Handles cases where only fact c is present.

## When to Use
- Emails mentioning "no workaround available" (fact c) without other priority conditions (a, b, d, e, f)

## Inputs / Expected Context
- Email content indicating no workaround (c) is available
- No explicit service failure (a), customer impact (b), deadline (d), executive sender (e), or urgent request (f)

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure or (b AND c) | provides: P0 assignment]
2. If shared logic does not apply (no a or b AND c), evaluate standalone fact c:
   - Assign P0 if no workaround (c) is explicitly stated
   - Default to P3 if no clear priority conditions are met

## Verification
Confirm email explicitly states "no workaround available" (c) without meeting conditions for P0 (a or b AND c). Check for absence of other priority triggers (d, e, f).

## Constraints / Guardrails
- Only apply standalone c logic when shared skill's conditions (a or b AND c) are unmet
- Do not assign P0 for implied no workaround without explicit statement
- Maintain default P3 if no priority conditions are satisfied

## Output
Priority P0 for emails with explicit no workaround (c) when other priority conditions (a, b, d, e, f) are not met
