---
name: HT-ht01-h11
description: |
  **Skill for Instance H11:**
---

# Hotel Selection Rule for H11

## Purpose
Determine the correct hotel when the lead guest arrives before 22:00 (d = false), takes a train (b = true), and it is their first visit (e = true).

## When to Use
When evaluating hotel selection for a business trip where the lead guest's arrival time, travel method, and first-visit status are explicitly defined.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: evaluating hotel selection conditions | provides: first true condition]
2. If the first true condition identified is **e** (first visit), exclude **Songting Hotel** as the correct label.
3. Apply additional testing with trajectories to confirm hotel mappings for cases where **b = true** and **e = true**.

## Verification
- Confirm the shared skill correctly identifies **e** as the first true condition in this scenario.
- Validate that **Songting Hotel** is excluded when **e** is the first true condition.

## Constraints / Guardrails
- Does not handle hotel selection directly, only applies exclusion rule based on condition evaluation.
- Requires all six facts (a-f) to be explicitly defined.
- Cannot resolve hotel mappings beyond excluding Songting when **e** is first true.

## Output
Exclusion of **Songting Hotel** when the first true condition is **e** (first visit).
