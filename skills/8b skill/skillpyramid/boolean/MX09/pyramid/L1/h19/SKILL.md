---
name: mx-mx09-h19
description: |
  Adjust priority based on conditions, prioritizing executive sender (e) or service failure (a) via reusable skill
---

# MX-mx09-h19 Priority Evaluation

## Purpose
Determine email priority using a reusable check for executive sender (e) or service failure (a) before evaluating other conditions.

## When to Use
- When assessing email priority with potential for executive involvement or service failure
- When no workaround (c) is explicitly stated

## Inputs / Expected Context
- Email content indicating executive sender (e) or service failure (a)
- Presence or absence of workaround (c)
- Stated deadlines (d) or urgent requests (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
2. If step 1 returns P0, assign priority immediately
3. If no P0 trigger, check if no workaround (c) is explicitly stated
4. If c is true, assign P0
5. If c is false, evaluate deadlines (d), urgent requests (f), or business impact (b) in order
6. Default to P3 if no conditions apply

## Verification
- Confirm executive status (e) or service failure (a) via the reusable skill
- Validate P0 assignment when either condition is true
- Ensure fallback to c, d, f, or b when no direct triggers exist

## Constraints / Guardrails
- Prioritizes executive/service failure triggers over other conditions
- Maintains original logic for c, d, f, and b when no P0 trigger exists
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true

## Output
- P0 when executive sender (e) or service failure (a) is detected
- P0 when no workaround (c) is explicitly stated
- P1-P3 based on remaining conditions or default
