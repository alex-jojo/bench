---
name: HT-ht10-h01
description: |
  Condition-to-hotel mapping for condition **a** (early morning meeting)
---

# Condition a - Early Morning Meeting Mapping

## Purpose
Define the hotel selection rule when condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true.

## When to Use
When evaluating business trip itineraries and condition **a** is true, this skill maps to **Hechuan Hotel**.

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule details
- Predefined hotel options

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition a is true | provides: ordered condition check]
2. If condition **a** is true, select **Hechuan Hotel** as the contract hotel

## Verification
Confirm that **Hechuan Hotel** is selected when condition **a** is true, and that the evaluation logic correctly prioritizes condition **a** over subsequent conditions.

## Constraints / Guardrails
- Only applies when condition **a** is explicitly true
- Relies on condition-evaluation-logic for ordered evaluation sequence
- Does not handle other conditions (b-f) or default hotel selection

## Output
Hotel selection mapping: **Hechuan Hotel** when condition **a** is true
