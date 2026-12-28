# L1 Skill Library

## R01-001

The action K2 adds track AD when CD is disconnected and AD is absent. The rule is triggered by CD's disconnection and AD's absence, but cross-feedback reveals inconsistencies where BC is added instead, suggesting exceptions when other tracks are prioritized. The condition prioritizes CD's disconnection and AD's absence, but unresolved scenarios persist due to conflicting outcomes in some cases.

## R01-002

When the action is K1, add the track AE to the state if it is not already present and the stations AB are not directly connected. If AB is connected, AE is not added, even if absent. This rule aligns with in_bucket examples where AE is added when AB is disconnected and contradicts cross_feedback cases where AE is omitted despite being absent when AB is connected. The update is to add AE if not present, but only when AB is not directly connected. Other cases remain unobserved and unverified.

## R01-003

When the action is K2 and the current state contains BD or BE, the next state adds BC. Otherwise, no change.

## R01-004

Pressing K3 removes the track BE from the map if it exists, or adds it if it does not, based on the current state of the map. The same button and relationship always select the same edit (toggle BE's presence). The skill's initial claim of 'adding BE regardless' is contradicted by counterexamples where BE is removed when present, indicating a toggle behavior rather than a forced addition. The correct rule is that K3 toggles BE's presence, aligning with the observed behavior in both in_bucket and cross_feedback examples. This resolves the contradiction between the skill's original assertion and the empirical evidence provided in the cross_feedback data, where BE is removed when present and added when absent. The edit is to toggle BE's presence, ensuring consistency with all observed outcomes.

## R01-005

The action K1 removes the direct track AB if it exists in the current state. If AB does not exist, K1 adds the track AE. The pre-press relationship for AB is direct if AB exists, otherwise it is disconnected. This rule accounts for both the in_bucket examples and the cross_feedback counterexamples, where AE is added when AB is absent, resolving inconsistencies in the original skill's claim that K1 only removes AB when present. The action's effect is determined solely by the presence of AB, with AE addition as a secondary, unconditioned effect when AB is absent. This aligns with the public task guide's requirement to separate observed changes through the same update. The rule is validated by the in_bucket cases where AB is removed and cross_feedback cases where AE is added when AB is absent, ensuring consistency across all states.

## R01-006

When the inspection pair CD is directly connected (i.e., the track CD exists), pressing action K2 removes the track AC. This is determined by checking if the pair CD has a direct track before the action, and if so, the edit targets the track AC.

## R01-007

The action K3 (BE) adds the track BE if B and E are directly disconnected (no track exists between them) and removes it if B and E are directly connected (track exists). This is determined by the pre-press relationship: if BE is absent, the track is added; if BE is present, the track is removed. The rule applies unconditionally based on the presence of the track before the press, with no exceptions.

## R01-008

When the action K1 (AB) is pressed, the relationship between stations A and B is disconnected, leading to the removal of track CD if and only if CD exists in the before state. This rule aligns with in_bucket examples where CD is removed when present, and cross_feedback counterexamples where CD is not removed when absent. The condition ensures consistency with both observed cases and the constraint that tracks cannot be removed if they do not exist. The exact update is to remove track CD if it is present in the before state, preserving unaffected tracks.

## R01-009

The action K3 (pair BE) removes track DE when BE is indirectly connected. The relationship of BE before the press is 'indirect', as BE is connected via intermediate stations (e.g., B-D-E). The edit removes DE, which is part of the indirect path, to adjust the network state.
