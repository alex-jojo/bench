---
name: track-modification-based-on-inspection-relationship
description: |
  Abstract skill for modifying tracks based on inspection pair connectivity state
---

# Track Modification Based on Inspection Pair Relationship

## Purpose
Define a generalized rule for how button presses modify the track map based on the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to that button.

## When to Use
When executing a button press (K1, K2, or K3) in a track network where the inspection pair's connectivity state needs to be evaluated before determining the edit.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship status of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Evaluate the pre-press relationship between the inspection pair's stations
2. Apply the following rule:
   - If the inspection pair is **disconnected**, add the direct track between them
   - If the inspection pair is **connected** (direct or indirect), modify the network by:
     - Adding/removing tracks on the indirect path
     - Adding/removing unrelated tracks to alter connectivity patterns
3. Execute the track modification as determined by the relationship state

## Verification
Confirm that the track modification aligns with the relationship state of the inspection pair before the press, following the pattern:
- Disconnected → Add direct track
- Connected → Modify network through indirect path or unrelated tracks

## Constraints / Guardrails
- This pattern does not guarantee specific track targets (e.g., which unrelated track to modify)
- Some variations may exist in how indirect connections are handled
- Specific implementation details depend on the lower-level skills

## Output
A track map modified according to the inspection pair's pre-press relationship state, following the generalized rule of adding direct tracks for disconnected pairs and modifying network connectivity for connected pairs.
