---
name: r10-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Button toggle logic
Pressing a button toggles its inspection pair track:
- **K1 (AB)**: If AB is present (direct), remove it (disconnected); if absent (disconnected/indirect), add it (direct)
- **K2 (CD)**: If CD is present (direct), remove it (disconnected); if absent (disconnected/indirect), add it (direct)
- **K3 (BE)**: If BE is present (direct), remove it (disconnected); if absent (disconnected/indirect), add it (direct)

## Relationship classification
Before pressing:
1. Check if the inspection pair has a direct track (track exists)
2. If not, determine if they are indirectly connected via other tracks
3. If neither, mark as disconnected

## Track preservation
All tracks except the inspection pair's track remain unchanged. Other tracks are not modified by the button press.

## Exception handling
Unresolved cases:
- R10/H05: K1 added BD instead of AB (data anomaly)
- R10/H15: K3 added AC instead of toggling BE (untested edge case)
- R10/H14: K2/CD toggling inconsistencies (possible data errors)

## Effect application
Apply the toggle to the inspection pair's track exactly once. Simultaneous changes to other tracks (e.g., R10/H04 BC addition) are considered external factors not governed by the button's rule.
