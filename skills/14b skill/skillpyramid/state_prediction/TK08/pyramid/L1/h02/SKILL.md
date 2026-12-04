---
name: state-prediction-tk08-h02
description: |
  Apply valve action rules for trajectory H02 using centralized comparison logic
---

# Valve Action Effects Based on Trajectory H02

## Purpose
Execute specific water level changes for V2 (B & C) and V3 (C & D) based on pre-determined rules after evaluating tank comparisons

## When to Use
When opening V2 or V3 valves in scenarios matching the observed conditions from trajectory H02

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V2 or V3) to be opened

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening valve | provides: comparison state (HIGH, LOW, EQUAL)]
2. For V2 (B & C):
   - If comparison returns EQUAL: Decrease A and B by 1 (e.g., [4,6,6,2] → [3,5,6,2])
   - If comparison returns LOW: Decrease B by 1 (e.g., [2,4,6,2] → [2,3,6,2])
3. For V3 (C & D):
   - If comparison returns HIGH: Decrease A and D by 1 (e.g., [3,4,6,3] → [2,4,6,2])

## Verification
Confirm that:
- The reuse reference correctly identifies comparison states before applying rules
- V2 EQUAL case decreases A and B by 1
- V2 LOW case decreases B by 1
- V3 HIGH case decreases A and D by 1

## Constraints / Guardrails
- Only applies to V2 and V3 valves
- Does not handle untested comparison states (V2 HIGH, V1 cases)
- Requires valid water levels [A, B, C, D] ≥ 0

## Output
Updated water levels [A, B, C, D] after applying the specified valve action rules
