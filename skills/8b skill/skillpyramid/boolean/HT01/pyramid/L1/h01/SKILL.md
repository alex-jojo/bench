---
name: HT-ht01-h01
description: |
  Hotel selection based on condition evaluation framework with priority a > b > c > d
---

# Hotel Selection with Condition Priority

## Purpose
Selects a hotel by evaluating trip conditions through a shared priority framework. This skill delegates condition checking to a reusable component while maintaining specific hotel mappings.

## When to Use
- When selecting hotels with condition-based logic
- When trip details include check-in times, meetings, and transportation
- When multiple conditions may apply to a trip

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: conditions a-f are evaluated | provides: priority-based hotel selection]
1. Delegates condition evaluation to the shared framework
2. Follows strict priority order (a > b > c > d)
3. Returns first true condition's mapped hotel or default

## Verification
- Confirm hotel selection matches first true condition's mapping
- Validate default hotel when all conditions false
- Ensure priority order is maintained through reuse

## Constraints / Guardrails
- Must use the shared condition-evaluation-priority skill
- Cannot override condition mappings in dependent skills
- Requires complete condition evaluation before default
- Preserves condition-specific hotel mappings in child skills

## Output
- Hotel name based on first true condition or default
