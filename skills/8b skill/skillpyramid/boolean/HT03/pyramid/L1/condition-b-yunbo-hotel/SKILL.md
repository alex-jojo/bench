---
name: condition-b-yunbo-hotel
description: |
  Selects Yunbo Hotel for train intercity arrivals (condition b = true) and delegates to condition-evaluation-workflow for other conditions
---

# Condition B - Yunbo Hotel Selection

## Purpose
Determines the contract hotel based on whether the lead guest's intercity leg is a train (condition `b = true`). Selects **Yunbo Hotel** for train arrivals and delegates to the standardized condition-evaluation workflow for other conditions.

## When to Use
- The lead guest's final intercity leg is a train (high-speed or conventional)
- All other conditions (a, c, d, e, f) are false or irrelevant
- No conflicting higher-priority conditions are met

## Inputs / Expected Context
- Lead guest's intercity travel method (train, flight, bus, car)
- Scheduled check-in date and time
- Meeting schedule (a condition)
- Trip duration (c condition)
- Arrival time (d condition)
- First visit status (e condition)
- Party size (f condition)

## Workflow
1. Check if the lead guest's intercity leg is a train (condition `b = true`)
2. If `b = true`, select **Yunbo Hotel** (confirmed by H02, H13, H14)
3. If `b = false`, [reuse skill: condition-evaluation-workflow | when: b = false | provides: hotel selection based on a, c, d, e, f]

## Verification
- Confirm **Yunbo Hotel** is selected when `b = true` (e.g., H02, H13, H14)
- Ensure condition-evaluation-workflow handles other conditions when `b = false`
- Validate that higher-priority conditions (a, c) override lower ones when true

## Constraints / Guardrails
- Prioritize `b` over other conditions when true
- Cannot override confirmed mappings from H02/H13/H14
- Default applies only when all conditions (a, c, d, e, f) are false
- Train includes high-speed and conventional passenger trains

## Output
- **Yunbo Hotel** when `b = true`
- Hotel selected by condition-evaluation-workflow when `b = false`
