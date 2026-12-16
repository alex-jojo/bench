# L1 Skill Library

## R11-001

When the before state contains the track BE, pressing K3 adds the track AC. Otherwise, the action has no effect. The next state is computed by adding AC if BE is present, leaving other tracks unchanged.

## R11-002

When the action is K3, the next state adds the track AE if the inspection pair BE is disconnected before the action. This rule applies consistently in positive examples where BE lacks a direct track, but it fails in cross-feedback cases where BE is connected, leading to contradictions. The rule does not account for scenarios where BE is connected yet AE is added, or where BE is connected but AE is not, indicating uncertainty in cases where BE's connectivity status is not explicitly disconnected.

## R11-003

When the inspection pair is AB, pressing K1 adds the track BE if the stations A and B are not directly connected. Otherwise, it leaves the map unchanged.

## R11-004

Pressing K2 adds the track CD if it is not already present in the before state. Otherwise, no change is made to the track map.

## R11-005

When pressing K2, if stations C and D are connected (direct or indirect), add the track CD to the map; if disconnected, add the track DE to the map. Other track changes are not governed by this rule.

## R11-006

When the inspection pair AB is present in the track map before pressing K1, the action removes the AB track. All other tracks remain unchanged. If AB is absent, the action has no effect.

## R11-007

When the action is K2 and the before state contains CD, the next state is the before state with AD removed if AD exists, otherwise unchanged.

## R11-008

When the action is K1 and the track CD is present in the before state, the next state removes CD. Otherwise, no change. The inspection pair AB is irrelevant to the edit, which always targets CD.

## R11-009

When the action is K3, if the track CE exists in the before state, remove it from the map. Otherwise, leave the state unchanged.
