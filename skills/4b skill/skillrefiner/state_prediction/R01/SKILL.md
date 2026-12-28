---
name: r01-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Button edits
For each button:
- If the inspection pair is **direct** (track exists), remove the track between the two stations.
- If the inspection pair is **disconnected** (track absent), add the track between the two stations.
- If the inspection pair is **indirect** (connected via other stations), add the track between the two stations.

## Exception handling
When the inspection pair is disconnected but the action targets a non-inspection-pair track (e.g., adding BC for K2 (CD)), this is considered an unresolved case. The rule applies to the inspection pair's track unless explicitly contradicted by a trace with the same button and relationship.

## State transitions
After the edit:
- The inspected track is modified (added/removed) as per the relationship.
- All other tracks remain unchanged unless specified in the action.

## Key observations
- R01/H01: K3 (BE) removes BE (direct) and adds BE (disconnected), confirming the rule.
- R01/H08: K3 (BE) adds BE when indirect, aligning with the rule.
- R01/H12: K3 (BE) adds BE when disconnected, removes BE when direct, supporting the rule.
- R01/H04: K2 (CD) adds BC (unrelated) when disconnected, indicating an unresolved exception.

## Conflicts
- R01/H04 and R01/H06 show actions conflicting with the rule, but these are marked as unresolved due to the problem's constraint that the same button and relationship select the same edit.
