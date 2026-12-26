---
name: HT-ht12-h11
description: |
  **Skill for Future Cases:** Trigger Qinglan Hotel selection via shared condition evaluation when condition `a` is true.
---

# Evaluate Condition a for Qinglan Hotel Selection

## Purpose
Delegate hotel selection to the shared evaluation process, with a specific focus on condition `a` mapping to Qinglan Hotel.

## When to Use
When the first meeting after check-in occurs strictly before 09:00 (condition `a` is explicitly true), and the shared evaluation process is available.

## Inputs / Expected Context
- A business trip itinerary with observations about:
  - Meeting times after check-in (condition `a` is explicitly true)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a-f evaluated in order | provides: hotel selection based on first true condition]
2. Confirm that the shared process evaluates condition `a` first and selects Qinglan Hotel if true.

## Verification
- Confirm that the shared process evaluates condition `a` before others.
- Validate that Qinglan Hotel is selected when `a` is true, as in trajectory H11.

## Constraints / Guardrails
- This skill only applies when condition `a` is explicitly true.
- The shared evaluation process must be available and correctly implemented.

## Output
Qinglan Hotel, selected via the shared evaluation process when condition `a` is true.
