---
name: state-prediction-r11-h09
description: |
  Skill: Button Press Effects on Track Map with Toggle Delegation
---

# Button Press Effects on Track Map

## Purpose
Determine the effect of button presses on the track map by delegating track toggling to a shared atomic operation for inspection pairs.

## When to Use
When analyzing button press outcomes for K1 (AB), K2 (CD), or K3 (BE) in trajectory H09, focusing on toggling tracks between inspection pairs using a reusable operation.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assignments (AB, CD, or BE)

## Workflow
1. Identify the button pressed (K1, K2, or K3) and its assigned inspection pair (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press for inspection pair | provides: toggle track between pair based on presence/absence]
3. For K1 (AB) and K2 (CD), this operation reliably toggles the assigned track.
4. For K3 (BE), observed inconsistencies remain (e.g., affecting CE, AE, or AC instead of BE), requiring further investigation.

## Verification
- Confirm the track between the inspection pair's stations has been toggled (added/removed) for K1 and K2.
- Note discrepancies for K3 and validate against trajectory data.

## Constraints / Guardrails
- Only applies to button presses with defined inspection pairs.
- Does not resolve inconsistencies in K3's behavior.
- Assumes consistent button-to-pair mapping as per inspection_pairs.

## Output
- Track toggled between assigned stations for K1 and K2.
- Documentation of unresolved K3 inconsistencies for further analysis.
