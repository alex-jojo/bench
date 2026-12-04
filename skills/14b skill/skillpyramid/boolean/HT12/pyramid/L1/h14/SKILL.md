---
name: HT-ht12-h14
description: |
  Exclude Qinglan Hotel when arrival is ≥22:00 on check-in date (d = true) and first visit (e = true), using standardized condition evaluation.
---

# Exclude Qinglan Hotel for Late Arrival First-Time Visitors

## Purpose
Ensure Qinglan Hotel is excluded when both d (late arrival) and e (first visit) are true by leveraging standardized condition evaluation.

## When to Use
When the lead guest's arrival is at or after 22:00 on the check-in date **and** the destination is a first visit.

## Inputs / Expected Context
- Boolean values for conditions a-f (especially d and e)
- Predefined condition-to-hotel mappings (specific to this instance)
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f evaluated | provides: hotel selection based on first true condition]
2. If the selected hotel is Qinglan Hotel **and** both condition d (late arrival) and condition e (first visit) are true, return the default hotel label instead.
3. Otherwise, return the hotel label determined by the standardized evaluation.

## Verification
Confirm that Qinglan Hotel is excluded only when both d and e are true, and that the standardized evaluation logic correctly identifies the first true condition before applying the exclusion rule.

## Constraints / Guardrails
- Only applies when both d and e are true
- Relies on the standardized evaluation logic for condition ordering
- Overrides the selected hotel only when Qinglan is chosen under the specific condition combination
- Does not affect other condition mappings or exclusion rules outside this scenario

## Output
The hotel label determined by the standardized evaluation, with Qinglan Hotel explicitly excluded when d and e are both true (replaced by the default hotel label in this case).
