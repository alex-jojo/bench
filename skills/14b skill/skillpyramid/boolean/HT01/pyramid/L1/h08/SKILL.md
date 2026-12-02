---
name: HT-ht01-h08
description: |
  **Provisional Skill:**
---

Confirms condition **a** (early meeting) overrides **e** (first visit) using shared condition evaluation logic.

**Supporting Trajectory ID:** H08  
**Unresolved Alternatives:** Hotel mapping rules remain implicit but follow shared evaluation framework.

# Evaluate Condition Priority for Hotel Selection (HT-ht01-h08)

## Purpose
Confirm condition **a** (meeting before 09:00) takes precedence over **e** (first visit) by reusing standardized condition evaluation logic.

## When to Use
When resolving hotel selection conflicts between condition **a** and **e** in business trip itineraries.

## Inputs / Expected Context
- Business trip itinerary with explicit condition definitions (a-f)
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. Validate the returned condition is **a** (meeting before 09:00)
3. Apply hotel selection rule corresponding to condition **a**
4. Confirm no lower-priority conditions (e.g., **e**) override the result

## Verification
- Confirm condition evaluation uses strict priority order (a > d > e > c > b > f)
- Validate **a** is correctly identified as first true condition in this scenario
- Ensure hotel selection follows **a**'s rule, not **e**'s

## Constraints / Guardrails
- Requires explicit condition definitions (a-f) in input
- Depends on shared evaluation skill for core logic
- Cannot resolve hotel mappings directly, only condition prioritization

## Output
Hotel selection rule determined by condition **a** (meeting before 09:00)
