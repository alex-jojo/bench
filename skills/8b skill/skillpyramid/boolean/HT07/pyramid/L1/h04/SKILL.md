---
name: ht07-h04-hotel-selection
description: |
  Selects the appropriate hotel based on trip itinerary data by reusing the standardized condition evaluation process.
---

# HT-ht07-h04 Hotel Selection

## Purpose
Selects the appropriate hotel based on trip itinerary data by leveraging the standardized condition evaluation process.

## When to Use
When evaluating hotel options for a business trip with specific conditions related to meeting times, travel modes, stay duration, and group size.

## Inputs / Expected Context
- Trip itinerary data including check-in date, meeting times, travel mode, stay duration, and group size.
- Access to the condition-evaluation-process skill for condition prioritization.

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: first true condition's mapped hotel]
2. Use the result from the condition-evaluation-process to select the final hotel option.

## Verification
Confirm the selected hotel matches the first true condition's mapped option from the condition-evaluation-process or defaults to Qinglan Hotel when all conditions are false.

## Constraints / Guardrails
- Relies on the condition-evaluation-process for strict condition prioritization (a > b > c > d > e > f).
- Assumes the condition-evaluation-process skill contains accurate condition-to-hotel mappings for this specific scenario.
- Does not redefine condition evaluation logic; delegates to the shared process.

## Output
Selected hotel name (Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel based on condition evaluation)
