---
name: state-prediction-r05-h07
description: |
  Apply button press effects to inspection pair tracks (AB/CD/BE) using shared toggle logic with edge case handling
---

# Button Press Effects Based on Station Relationships

## Purpose
Execute button press actions for inspection pairs (AB/CD/BE) by delegating track toggling to the shared atomic capability, with explicit handling of known edge cases.

## When to Use
When processing button presses for inspection pairs (K1-K3) and modifying tracks according to station connectivity states, while accounting for implementation discrepancies.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)
- Known edge case: K3 (BE) may add CE instead of BE when B-E are disconnected

## Workflow
1. Identify the inspection pair assigned to the button press (AB/CD/BE)
2. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]
3. Handle edge cases explicitly:
   - For K3 (BE) when B-E are disconnected, verify if CE was added instead of BE (step 2 anomaly)

## Verification
- Confirm the track between the inspection pair is toggled (removed if present, added if absent)
- For disconnected states, verify a connecting track is added (direct or via intermediate station)
- For K3 (BE) when disconnected, check for CE addition as an exception

## Constraints / Guardrails
- Relies on the shared atomic capability for core track toggling
- Does not handle edge cases where button presses affect unrelated tracks
- Explicitly notes unresolved K3 (BE) discrepancy when B-E are disconnected
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path)

## Output
- Updated track map with the inspection pair's track toggled based on relationship state
- Documentation of unresolved K3 (BE) edge case when B-E are disconnected
