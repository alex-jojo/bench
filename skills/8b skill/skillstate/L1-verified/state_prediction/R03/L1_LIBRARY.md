# L1 Skill Library

## R03-001

When action K1 is pressed, if the before state does not contain the track AB, add the track AC. Otherwise, remove the track AD. The rest of the tracks remain unchanged. This rule addresses both the addition of AC when AB is absent and the removal of AD when AB is present, resolving inconsistencies in the cross-feedback examples.

## R03-002

When the action is K2, the next state adds the track AE regardless of the current state, as observed in all transitions where K2 was pressed. This rule applies unconditionally for K2, as the inspection pair CD consistently triggers the addition of AE.

## R03-003

When the action is K2, the track CD is toggled (added if absent, removed if present). However, exceptions exist in specific states where CD remains unchanged despite the action, indicating incomplete or context-dependent behavior. The rule applies generally but is not universally deterministic due to observed counterexamples. The exact update toggles CD, but its effectiveness depends on unobserved conditions not captured in the provided examples.

## R03-004

When the action K3 is pressed and the stations B and E are disconnected, the track DE is added to the map. This rule applies if the inspection pair BE is disconnected, and the edit targets the track DE, which is added to the state regardless of other tracks, as long as the condition of B and E being disconnected holds.

## R03-005

Pressing K1 removes the track AD if it exists in the before state. The rule applies when AD is present; otherwise, no change occurs. The inspection pair AB is irrelevant to the track modification, which targets AD based on the presence of that specific track in the before state.

## R03-006

When the action is K3 and the before state contains the track BC, pressing K3 removes BC. Otherwise, BC remains unchanged. The rule applies specifically to the track BC, which is indirectly related to the inspection pair BE through the station B. The effect is deterministic based on BC's presence, independent of other tracks or the inspection pair's direct relationship to E.

## R03-007

When the action K2 is pressed, if the track CD is not present in the before state, the track BD is removed from the map.

## R03-008

When the action is K1 and the track BE is present in the before state, pressing the button removes BE. Otherwise, no change. This rule applies because all observed transitions where BE was present before the action resulted in its removal, indicating a direct dependency between the action and the presence of BE.

## R03-009

When the action K3 is pressed, if the before state contains the track BE, it is removed. Otherwise, the track remains unchanged. This rule applies when the inspection pair BE is targeted by K3, and the presence of BE in the before state determines the removal of the track.
