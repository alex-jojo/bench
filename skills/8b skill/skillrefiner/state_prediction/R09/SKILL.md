---
name: r09-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Core Rule
Each button toggles its inspection pair's track based on the pre-press relationship:
- **K1 (AB)**: If AB is *direct*, remove AB; otherwise, add AB.
- **K2 (CD)**: If CD is *direct*, remove CD; otherwise, add CD.
- **K3 (BE)**: If BE is *direct*, remove BE; otherwise, add BE.

## Exceptions
Unresolved interactions where buttons affect non-inspection-pair tracks (e.g., K3 removing AD in R09/H01) are noted but not part of the core rule. These may depend on state-specific dependencies or unobserved interactions.

## Pre-Press Relationship Classification
To apply the rule, classify the inspection pair's relationship before the press:
1. **Direct**: A direct track exists between the stations.
2. **Indirect**: Stations are connected via other stations.
3. **Disconnected**: No route connects the stations.

## Effect Application
- The toggle operation applies only to the inspection pair's track.
- All other tracks remain unchanged unless explicitly modified by an exception (marked as unresolved).

## Key Observations
- **R09/H17**: K3 toggles BE directly (adds when disconnected, removes when direct).
- **R09/H01**: K3's removal of AD conflicts with the core rule but is considered an unresolved exception.
- **R09/H05**: K3 removes BE when direct, aligning with the core rule.
- **R09/H15**: K3's effect on AD is an untested interaction not covered by the core rule.

Confidence: 0.85