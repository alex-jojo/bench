---
name: r12-next-state
description: Predict the complete state after one action.
---
# Task

## Rules
- When the inspection pair is **directly connected**, the button **removes the track** between its stations.
- When the inspection pair is **disconnected**, the button **adds a track connecting one of the stations to a station in the goal network** (e.g., A→D, B→D, A→E, B→E).
- When the inspection pair is **indirectly connected**, the button **adds a track connecting one of the stations to a station in the goal network** (e.g., A→D, B→D).

## Key Observations
- **K1 (AB)**: Removes AB when direct, adds AE/AB when disconnected. (R12/H07, R12/H10)
- **K2 (CD)**: Removes CD when direct, adds CD when disconnected. (R12/H01, R12/H11)
- **K3 (BE)**: Removes BE when direct, adds AD/BD when disconnected. (R12/H06, R12/H10)
- **Exceptions**: R12/H02 (K3 BE direct → added AD), R12/H08 (K3 BE direct → added AD). These suggest the edit may depend on the goal network's structure, not just the inspection pair's relationship.

## Conflicts and Resolutions
- **R12/H10**: K1 (AB disconnected) added AE instead of AB. This aligns with the rule to connect to the goal network (E is a goal station).
- **R12/H06**: K3 (BE disconnected) added BD instead of BE. This aligns with connecting B to D (a goal-relevant station).

## Unresolved Cases
- The exact track added when disconnected depends on the goal network's current state. The same button/relationship may add different tracks if the goal network includes different stations (e.g., D vs. E).