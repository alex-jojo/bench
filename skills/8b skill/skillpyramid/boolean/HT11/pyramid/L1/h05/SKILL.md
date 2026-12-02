---
name: ht-ht11-h05
description: |
  Determines hotel selection when condition `a` is true, prioritizing hotels other than "Hechuan Hotel" as indicated by feedback.
---

# HT-ht11-h05: Condition A Hotel Exclusion Rule

## Purpose
Identifies hotel selection when condition `a` is true, prioritizing hotels other than "Hechuan Hotel" as indicated by feedback.

## When to Use
- When condition `a` evaluates to true
- When "Hechuan Hotel" must be explicitly excluded

## Inputs / Expected Context
- Trip itinerary with meeting time details
- Hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)
- Reuse of condition-evaluation-logic for core selection logic

## Workflow
1. [reuse skill: condition-evaluation-logic | when: `a` is true | provides: condition-based hotel selection]
2. Validate output excludes "Hechuan Hotel" as per observed feedback
3. Return selected hotel from remaining options

## Verification
- Confirm "Hechuan Hotel" is not selected when `a` is true
- Ensure output matches condition-evaluation-logic's result

## Constraints / Guardrails
- Only applies when `a` is explicitly true
- Relies on condition-evaluation-logic's mapping for hotel selection
- Excludes "Hechuan Hotel" based on historical feedback

## Output
Hotel name from [Songting Hotel, Yunbo Hotel, Qinglan Hotel] when `a` is true
