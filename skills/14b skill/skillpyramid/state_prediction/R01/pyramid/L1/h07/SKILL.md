---
name: state-prediction-r01-h07
description: |
  Provisional Skill for Instance H07 with Track Toggle Reuse
---

# Provisional Skill for Instance H07

## Purpose
Apply button-specific track modifications using a shared relationship-based toggle mechanism and indirect path handling.

## When to Use
When processing button presses (K1, K2, K3) in the observed trajectory H07, where track edits depend on the inspection pair's pre-press relationship state.

## Inputs / Expected Context
- Current map state with all existing tracks
- Button press (K1, K2, K3) mapping to inspection pairs (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Identify the button press and its assigned inspection pair:
   - K1: AB
   - K2: CD
   - K3: BE
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair
   - Indirect: No direct track, but connected via other stations
   - Disconnected: No route exists between the pair
3. Apply edits using relationship-based rules:
   - If **direct** or **disconnected**: [reuse skill: track-toggle-based-on-relationship | when: direct or disconnected relationship | provides: toggle inspection pair track]
   - If **indirect**: 
     - For K1 (AB): [reuse skill: indirect-path-modification | when: indirect AB relationship | provides: remove AE]
     - For K2 (CD): [reuse skill: indirect-path-modification | when: indirect CD relationship | provides: add AD]
     - For K3 (BE): [reuse skill: indirect-path-modification | when: indirect BE relationship | provides: remove DE]

## Verification
- For direct/disconnected relationships: Delegate validation to [reuse skill: track-toggle-based-on-relationship]
- For indirect relationships: Validate specific track modifications (AE, AD, DE) through indirect-path-modification skill.

## Constraints / Guardrails
- Direct and disconnected edits are strictly delegated to [reuse skill: track-toggle-based-on-relationship].
- Indirect edits require specific track modifications not covered by the shared toggle mechanism.
- Unresolved cases (e.g., K3 with BE disconnected) remain untested but follow the shared toggle pattern.

## Output
A modified map state with:
- Inspection pair track toggled (added/removed) for direct/disconnected relationships via shared mechanism
- Specific auxiliary track modifications (AE, AD, DE) for indirect relationships
- All other tracks preserved unchanged
