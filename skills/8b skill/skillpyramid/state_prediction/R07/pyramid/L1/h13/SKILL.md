---
name: state-prediction-r07-h13
description: |
  Skill: Button Effect and Relationship Classification with reused toggle logic
---

# Button Effect and Relationship Classification  
## Purpose
Analyzes button effects and classifies station relationships based on track states and inspection pair toggles.

## When to Use
When evaluating button presses (K1-K3) and determining station relationships (direct, indirect, disconnected) before and after track modifications.

## Inputs / Expected Context
- Current map state with track presence/absence
- Inspection pair assignments (K1: AB, K2: CD, K3: BE)
- Button press action (K1, K2, or K3)

## Workflow
1. **Identify Inspection Pair**: Map the button to its inspection pair (K1→AB, K2→CD, K3→BE).
2. **Classify Pre-Press Relationship**:
   - Check if the inspection pair's track exists in the `before` state.
   - Determine connectivity via existing tracks (direct/indirect/disconnected).
3. **Apply Track Toggle**:
   ```text
   [reuse skill: toggle-inspection-pair-track | when: K1/K2/K3 button press | provides: AB/CD/BE track toggle]
   ```
   - Toggle the inspection pair's track (add if absent, remove if present).
4. **Post-Press Analysis**:
   - Re-evaluate station connectivity using the updated map state.
   - Validate trajectory consistency with observed track changes.

## Verification
- Confirm the inspection pair's track is toggled in the map state.
- Ensure relationship classification matches the `before` state's connectivity.

## Constraints / Guardrails
- Only modifies the inspection pair's track as defined by the button.
- Preserves other tracks and does not alter indirect connections.

## Output
- Updated map state with toggled inspection pair track
- Relationship classification (direct/indirect/disconnected) for the inspection pair
