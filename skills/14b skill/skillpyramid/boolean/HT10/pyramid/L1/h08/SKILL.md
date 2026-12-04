---
name: HT-ht10-h08
description: |
  Maps condition **a** (early meeting time) to **Qinglan Hotel** in the condition evaluation sequence.
---

# Condition-a-to-Qinglan-Hotel Mapping

## Purpose
Define the hotel selection rule for when condition **a** (meeting starts strictly before 09:00 on the day after check-in) is true.

## When to Use
When evaluating business trip itineraries and condition **a** is determined to be true during the ordered condition evaluation process.

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule)
- [reuse skill: condition-evaluation-logic | when: condition sequence evaluation | provides: ordered condition-to-hotel selection]

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition sequence evaluation | provides: ordered condition-to-hotel selection]
2. If condition **a** is true during evaluation, this skill maps it to **Qinglan Hotel**

## Verification
Confirm that when condition **a** is true, the evaluation logic selects **Qinglan Hotel** as per this mapping rule. Validate against trajectory **H08** (meeting at 08:30 → Qinglan Hotel).

## Constraints / Guardrails
- Only applicable when condition **a** is true
- Must be evaluated before other conditions in the sequence
- Does not override earlier conditions in the evaluation order

## Output
Hotel selection mapping for condition **a** → **Qinglan Hotel**
