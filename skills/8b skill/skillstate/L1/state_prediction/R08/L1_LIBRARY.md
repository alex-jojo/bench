# L1 Skill Library

## R08-001

When the action is K1 and the before state does not contain AB, the next state includes AB. Otherwise, AB is removed.

## R08-002

When the action is K2 and the before state contains the track CD, the next state is the before state with the track AC added.

## R08-003

When K3 is pressed and the stations B and E are connected through an indirect route (not directly linked by a track), the track CD is added. If B and E are directly connected or disconnected, no change occurs.

## R08-004

When the relationship between AB is disconnected, pressing K1 adds the track CE. Otherwise, the action has no effect.

## R08-005

When the action is K2, the next state is the before state with the track DE added. The inspection pair CD is irrelevant to the track addition, as the same action consistently adds DE regardless of the current state's composition.

## R08-006

When the action K3 is pressed, the track AD is removed if it exists in the before state. The condition is that AD is present, and the next state is the before state with AD removed. This rule applies because in all observed transitions, AD is consistently removed when K3 is pressed, regardless of other tracks, indicating a direct dependency on the presence of AD.

## R08-007

When the action is K2, the next state is the current state with the track BC removed. This applies when the inspection pair is CD, and the track BC is present before the action. The rule removes BC regardless of other tracks, ensuring the next state excludes BC while preserving all other tracks.

## R08-008

When the before state includes the track AB, pressing K1 removes the track BD. Otherwise, the effect is unspecified.

## R08-009

When the action K3 is pressed, if the track BE exists in the current state, it is removed. Otherwise, the state remains unchanged.
