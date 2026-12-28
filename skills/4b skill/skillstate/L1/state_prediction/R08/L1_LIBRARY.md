# L1 Skill Library

## R08-001

When the inspection pair K1 (AB) has an indirect relationship before the press, the action adds the track AB to the map.

## R08-002

When the inspection pair (CD) is in a direct relationship (i.e., connected by a track), the action K2 adds the track AC. This is determined by the before state's direct connection between C and D, which triggers the addition of AC to connect C to A, regardless of other tracks. The rule applies when the inspection pair is directly connected, and the next state includes AC as a new track.

## R08-003

The action K3 adds the track CD. Before the press, the inspection pair BE has an indirect relationship, meaning BE is connected through other stations but lacks a direct track. The rule is: when K3 is pressed, CD is added to the map, and if BE is indirectly connected, the action ensures CD is present to maintain connectivity.

## R08-004

When the action is K1 (AB) and the relationship is direct (AB is connected directly), the edit adds the track CE. The next state includes CE if AB is directly connected, otherwise the edit is not applied. The rule applies to all transitions where the before state contains AB directly connected, and the next state adds CE.

## R08-005

When the inspection pair CD is disconnected (no direct track and no indirect connection via other stations), the action K2 adds the track DE to the map.

## R08-006

When the action is K3 (pair BE), the edit is to remove the track AD if AD is present in the before state. The relationship for BE is classified as indirect when AD is removed, as BE is connected through other stations (e.g., BD and AD) but lacks a direct track. The next state is computed by removing AD, leaving other tracks unchanged.

## R08-007

When action K2 is performed, if the track BC is present in the current state, it is removed. The next state is the previous state without BC.

## R08-008

The action K1 removes the track BD if it exists in the current state. When applied, it checks for the presence of BD and removes it, leaving all other tracks unchanged.

## R08-009

The action K3 (BE) removes the track BE if it is directly connected. The rule is: when the relationship of BE is direct, the track BE is removed, resulting in the next state excluding BE.
