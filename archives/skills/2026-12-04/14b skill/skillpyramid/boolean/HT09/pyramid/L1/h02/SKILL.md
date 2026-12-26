---
name: HT-ht09-h02
description: |
  **Skill:**
---

# Evaluate Conditions and Select Hotel for HT-ht09-h02

## Purpose
Delegate hotel selection to the shared evaluation logic while maintaining instance-specific condition prioritization.

## When to Use
When processing business trip itineraries where condition **a** (early meeting) takes precedence over other factors like **d** or **b**.

## Inputs / Expected Context
- Business trip itinerary with evaluated conditions (a-f)
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse reference to `evaluate-conditions-select-hotel` for core logic

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation needed | provides: hotel selection based on ordered conditions]
2. If condition **a** is true, map to **Songting Hotel** (per instance-specific prioritization)
3. If **a** is false, fall back to default evaluation order (a → b → c → d → e → f) with **Qinglan Hotel** as fallback

## Verification
- Confirm condition **a** is evaluated first in this instance
- Validate fallback to standard evaluation order when **a** is false
- Ensure **Songting Hotel** is selected when **a** is true

## Constraints / Guardrails
- Must maintain **a** prioritization per instance-specific guidance
- Default fallback must follow standard condition evaluation order
- Cannot override the shared evaluation logic's core sequence

## Output
Hotel selected based on condition **a** priority or standard evaluation fallback
