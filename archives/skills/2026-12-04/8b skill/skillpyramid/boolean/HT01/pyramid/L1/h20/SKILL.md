---
name: HT-ht01-h20
description: |
  Selects Hechuan Hotel when condition `c` (three consecutive nights) is true, using shared condition evaluation priority framework
---

# Hotel Selection for Three-Night Stay

## Purpose
Selects **Hechuan Hotel** when the trip includes three consecutive nights (`c` is true), using the shared condition evaluation framework.

## When to Use
- When the trip has a stay of three or more consecutive nights
- When condition `c` is true and no higher-priority conditions apply

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Stay duration (c)
- Results from condition-evaluation-priority skill

## Workflow
1. [reuse skill: condition-evaluation-priority | when: `c` is true | provides: priority-based hotel selection]
2. If condition `c` is true, return **Hechuan Hotel** as the selected hotel

## Verification
- Confirm condition `c` is true
- Validate **Hechuan Hotel** is selected when no higher-priority conditions apply

## Constraints / Guardrails
- Must follow shared priority order (a > b > c > d)
- Cannot override condition mappings in the shared skill
- Requires complete condition evaluation before default

## Output
- **Hechuan Hotel** when condition `c` is true and no higher-priority conditions apply
