# L1 Skill Library

## R06-001

When the before state does not contain the track AB, pressing K1 adds the track AB. All other tracks remain unchanged.

## R06-002

When the before state contains the track CD, pressing K2 adds the track BC. Otherwise, the effect is not specified.

## R06-003

When the action is K3 and the track BE is not present, add the track BE to the map.

## R06-004

When the action is K1 and the track CD is not present in the before state, the next state includes CD added. Otherwise, CD is removed.

## R06-005

When the action is K2, the next state adds the track DE regardless of the current state, as the inspection pair CD is always associated with this action and the effect consistently adds DE.

## R06-006

When the action is K2 and the track AC is present in the before state, the next state removes AC. Otherwise, the next state remains unchanged. This rule applies specifically to the removal of AC when K2 is pressed, based on the observed transitions where AC is consistently removed in all cases where it exists in the before state.

## R06-007

When the action K3 is pressed and the track AD is present in the before state, remove the track AD. Otherwise, leave the state unchanged.

## R06-008

When the action is K1 and the before state contains the track AB, remove the track AE. Otherwise, leave all tracks unchanged.

## R06-009

When the action is K3, if the before state contains the track BE, remove BE from the track list; otherwise, leave the track list unchanged.
