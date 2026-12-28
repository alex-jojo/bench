# L1 Skill Library

## R12-001

The action K1 adds the track AB if it is not already present in the before state. The next state includes AB when it was missing, with all other tracks unchanged.

## R12-002

Pressing K3 adds the track AD to the map regardless of the current state, as the inspection pair BE always triggers the addition of AD when the button is pressed.

## R12-003

The action 'K1' adds the track 'AE' to the map when the inspection pair 'AB' is disconnected. This is determined by the observed transitions where AE is consistently added in all cases, indicating the rule applies universally for K1 regardless of the before state's connectivity, though the problem states that the same button and relationship always select the same edit. The rule is tentative due to conflicting implications about the relationship's state.

## R12-004

When the action is K3 (BE) and the pair BE is disconnected, add the track BD to connect B to D, which indirectly links BE through D.

## R12-005

The action K2 adds the track CD to the map if it is not already present. The condition is that CD is not in the before state. The next state includes CD if it was missing, otherwise it remains unchanged.

## R12-006

When the action K2 is pressed, the track AC is removed if it exists in the current state. This is determined by the inspection pair CD, where the relationship between C and D is direct, and the action targets the removal of AC, which is a direct track between A and C. The rule applies when AC is present, and the action K2 is executed, resulting in its removal regardless of other tracks.

## R12-007

When the inspection pair AB is directly connected, the action K1 removes the track BE.

## R12-008

When the action is K2 and the before state contains the track CD, remove CD from the state. The next state is the before state with CD removed if present, otherwise unchanged.

## R12-009

When the inspection pair BE is disconnected, the action K3 removes the track CE.
