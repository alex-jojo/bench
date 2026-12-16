# L1 Skill Library

## R02-001

Pressing K1 adds the track AB if it is not already present in the current state; otherwise, it leaves the track unchanged. The condition is that AB is absent from the before state, and the next state is the before state with AB added.

## R02-002

When the inspection pair CD is disconnected, pressing K2 adds the track BC. If CD is indirectly connected, the action adds BC; if directly connected, it removes BC. The rule applies when the inspection pair's relationship is disconnected or indirect, and the exact track added or removed is determined by the inspection pair's state.

## R02-003

When action K3 is pressed, if the track BE is not present in the current state, add it. Otherwise, leave the tracks unchanged.

## R02-004

When the action is K1, the next state is the current state with the track CD added, regardless of existing tracks. This rule applies because all observed transitions show that pressing K1 adds CD to the track list, indicating a direct addition of CD without dependency on the pre-press state of AB or other tracks.

## R02-005

When the action is K3, the next state is the before state with the track DE added. This rule applies unconditionally as all transitions show DE being added regardless of the initial track configuration, indicating the edit targets DE directly based on the inspection pair BE's association with the action.

## R02-006

When the action is K2, the track AD is removed. The condition is that the inspection pair is CD, and the action is K2. The next state is computed by removing the track AD from the before state, leaving all other tracks unchanged.

## R02-007

When the action is K3 and the track AE exists in the before state, the next state is the before state with AE removed. This rule applies because K3's inspection pair BE is connected to E, and AE is the only track consistently removed across all transitions involving K3, indicating a direct removal of AE when present.

## R02-008

When the action is K2 and the track CD is present, remove CD from the track map. Otherwise, leave the track map unchanged.

## R02-009

When the action is K1 and the track CE exists in the before state, the next state removes CE. Otherwise, the state remains unchanged.
