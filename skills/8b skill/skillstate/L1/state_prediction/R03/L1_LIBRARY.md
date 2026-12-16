# L1 Skill Library

## R03-001

When action K1 is pressed, if the before state does not contain the track AB, add the track AC. Otherwise, leave the state unchanged.

## R03-002

When the action is K2, the next state adds the track AE regardless of the current state, as observed in all transitions where K2 was pressed. This rule applies unconditionally for K2, as the inspection pair CD consistently triggers the addition of AE.

## R03-003

When the action is K2 and the current state does not include the track CD, the next state adds CD. Otherwise, the track remains unchanged.

## R03-004

When the action K3 is pressed and the stations B and E are disconnected, the track DE is added to the map. This rule applies if the inspection pair BE is disconnected, and the edit targets the track DE, which is added to the state regardless of other tracks, as long as the condition of B and E being disconnected holds.

## R03-005

Pressing K1 removes the track AD if it exists in the before state. The rule applies when AD is present; otherwise, no change occurs. The inspection pair AB is irrelevant to the track modification, which targets AD based on the presence of that specific track in the before state.

## R03-006

When the action is K3 and the before state contains the track BC, pressing K3 removes BC. Otherwise, the track BC remains unchanged. The rule applies only when BC exists in the before state, and the action K3 specifically targets its removal based on the inspection pair BE's relationship to B and E.

## R03-007

When the action K2 is pressed, if the track CD is not present in the before state, the track BD is removed from the map.

## R03-008

When the action is K1 and the track BE is present in the before state, pressing the button removes BE. Otherwise, no change. This rule applies because all observed transitions where BE was present before the action resulted in its removal, indicating a direct dependency between the action and the presence of BE.

## R03-009

When the action K3 is pressed, if the before state contains the track BE, it is removed. Otherwise, the track remains unchanged. This rule applies when the inspection pair BE is targeted by K3, and the presence of BE in the before state determines the removal of the track.
