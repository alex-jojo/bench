# L1 Skill Library

## R05-001

When the before state does not include the track AB, pressing K1 adds AB. The next state is the before state with AB included, and all other tracks remain unchanged. This rule applies when AB is absent, ensuring the addition of AB while preserving other tracks.

## R05-002

When the relationship between stations C and D is indirect, pressing K2 adds the track BC. Otherwise, no change occurs.

## R05-003

When the action is K3, if the track BE is not present in the before state, add it to the tracks. Otherwise, remove it.

## R05-004

When the track BE is not present in the current state, pressing K3 adds the track CE. Otherwise, no change.

## R05-005

When the action is K1 and the before state contains any track involving station D or E, the next state adds the track DE. Otherwise, the track DE is not added.

## R05-006

When the action K1 is pressed, the track AC is removed if it exists in the before state. This is determined by checking if AC is present in the list of tracks before the action. If AC is present, it is removed; otherwise, no change occurs. The inspection pair AB is not directly relevant to the track being modified, as the action specifically targets the removal of AC based on its presence in the current state.

## R05-007

When action K2 is pressed and the track CD is not present in the before state, the track AE is removed. This rule applies when the relationship between C and D is disconnected or indirect, ensuring AE's removal regardless of other tracks.

## R05-008

Pressing K3 removes the track BD when it exists in the current state. The condition is that BD is present before the action. The next state is derived by removing BD from the existing tracks, leaving all other tracks unchanged.

## R05-009

When the action is K2 and the inspection pair CD is present in the before state, the next state removes CD. The rule applies only when CD exists in the before tracks, toggling its presence with each press. Other cases are left open.
