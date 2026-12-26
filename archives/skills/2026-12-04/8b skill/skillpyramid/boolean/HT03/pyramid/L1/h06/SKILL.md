---
name: ht03-h06
description: |
  Selects hotel based on condition evaluation workflow for instance H06
---

# HT-ht03-h06 Hotel Selection

## Purpose
Determines the contract hotel for instance H06 by leveraging the standardized condition evaluation workflow. This skill delegates condition checks to a shared atomic skill while retaining instance-specific context.

## When to Use
- For trip itineraries matching instance H06's observation pattern
- When condition a (meeting before 09:00) is true but Hechuan Hotel is invalid
- When requiring fallback to condition d or e evaluations

## Inputs / Expected Context
- Scheduled check-in date: 2023-10-05
- Meeting schedule: 08:30 on 2023-10-06
- Trip duration: 2 nights
- Arrival time: 22:30 on 2023-10-05
- First visit status: true
- Party size: 2 people
- Intercity transport: flight (condition b false)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition a → c → d → e → f | provides: priority-based hotel selection]
2. If condition a is true but Hechuan Hotel is invalid, trigger fallback evaluation
3. Verify hotel selection against condition d (arrival after 22:00) and e (first visit) mappings

## Verification
- Confirm workflow delegates to condition-evaluation-workflow
- Ensure Hechuan Hotel is excluded when condition a is true
- Validate fallback to condition d or e if condition a mapping is invalid

## Constraints / Guardrails
- Must use condition-evaluation-workflow for condition checking
- Cannot override shared workflow's priority order (a → c → d → e → f)
- Requires explicit fallback logic for condition a mismatches
- Preserves instance-specific arrival time and meeting schedule context

## Output
Selected hotel from condition-evaluation-workflow's output (Qinglan Hotel or alternative based on conditions)
