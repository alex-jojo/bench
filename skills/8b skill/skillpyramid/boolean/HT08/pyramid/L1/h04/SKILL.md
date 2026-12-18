---
name: HT-ht08-h04
description: |
  Determines hotel selection when condition **a** (meeting before 09:00) is true, excluding \"Songting Hotel\" based on feedback.
---

# Hotel Selection for Early Meeting Condition

## Purpose
Selects a hotel when condition **a** (meeting starts before 09:00 on the day after check-in) is true, ensuring \"Songting Hotel\" is excluded based on feedback.

## When to Use
- When condition **a** is explicitly met
- When feedback rules out \"Songting Hotel\" for this condition

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule confirming start before 09:00
- Hotel options including \"Songting Hotel\"

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a→b→c are evaluated | provides: first true condition result]
2. If condition **a** is confirmed as true:
   - Exclude \"Songting Hotel\" from valid options
   - Apply hotel selection logic for condition **a** (e.g., prioritize other hotels based on feedback)
3. If condition **a** is false but other conditions are true, delegate to condition-evaluation-workflow for final selection

## Verification
- Confirm \"Songting Hotel\" is excluded when condition **a** is true
- Validate condition-evaluation-workflow correctly identifies condition **a** as true
- Ensure no direct hardcoded hotel mappings remain

## Constraints / Guardrails
- Only applies to condition **a** logic
- Relies on condition-evaluation-workflow for condition prioritization
- Does not handle hotel-specific mappings for other conditions

## Output
- Hotel selection excluding \"Songting Hotel\" when condition **a** is true
- Delegates to condition-evaluation-workflow for other conditions
