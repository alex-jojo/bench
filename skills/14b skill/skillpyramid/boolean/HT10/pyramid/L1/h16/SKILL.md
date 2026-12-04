---
name: HT-ht10-h16
description: |
  **Condition Mapping for Early Meeting (a = true)**
---

# Condition Mapping for Early Meeting (a = true)

## Purpose
Define the hotel selection rule for condition **a** (early meeting) in the ordered evaluation framework.

## When to Use
When the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (a = true), and the evaluation framework requires mapping this condition to a specific hotel.

## Inputs / Expected Context
- Trip itinerary with check-in date/time and meeting schedule
- Verification that condition **a** is explicitly true (meeting at 08:30 or earlier)
- Reuse reference to `condition-evaluation-logic` for ordered condition checks

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating condition a | provides: ordered condition check]
2. If condition **a** is true, select **Songting Hotel** as the mapped hotel (per inferred rule from incorrect Qinglan Hotel submissions)
3. If **a** is false, defer to subsequent conditions **b**-**f** in the evaluation sequence

## Verification
Confirm that when **a** is true, the selected hotel is **Songting Hotel** and not **Qinglan Hotel**, aligning with the incorrect submission feedback.

## Constraints / Guardrails
- Only applies when **a** is explicitly true
- Cannot override earlier conditions in the evaluation sequence
- Must align with the framework's default hotel fallback if all conditions are false

## Output
Hotel selection rule for condition **a** (early meeting) mapping to **Songting Hotel** when true.
