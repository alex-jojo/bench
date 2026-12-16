# L1 Skill Library

## R09-001

When the action K1 is pressed, the track AB is toggled (added if absent, removed if present). This rule is consistent with the in_bucket examples where AB's presence is directly altered by the action. However, the cross_feedback counterexamples show discrepancies, indicating that the rule may not universally apply due to unobserved conditions or exceptions. The rule remains valid for the positive examples but is contradicted in specific cases where AB persists or is missing despite the action, leaving uncertainty in edge scenarios.

## R09-002

When the action is K2 and the before state does not contain the track AC, pressing K2 adds the track AC. The inspection pair CD is irrelevant to the track modification, as the action consistently adds AC regardless of the current connections between C and D. The rule applies when AC is absent in the before state, ensuring the exact update of adding AC while preserving all other tracks.

## R09-003

When the action is K2, the next state adds the track BD if it is not already present. All other tracks remain unchanged unless explicitly modified by the action.

## R09-004

Pressing K3 toggles the presence of track BE: adds it if absent, removes it if present. This rule holds in most cases but has exceptions where BE remains absent after pressing K3 even when it was not present before, or remains present despite being present before. The exact conditions governing these exceptions remain unobserved and unspecified.

## R09-005

When the action is K1 and the before state does not contain DE, the next state adds DE. This rule applies because all observed transitions show DE being added when it was absent, and the inspection pair AB (associated with K1) does not directly influence the added track DE. The condition testable on before is the absence of DE in the track list.

## R09-006

When pressing K3, the track AD is removed if it exists in the current state. The condition is that AD is present before the action, and the next state excludes AD while retaining all other tracks.

## R09-007

When pressing K1, if the track AE exists and the track AB does not exist in the before state, remove AE. Otherwise, leave AE unchanged. This rule aligns with all consistent examples and resolves the counterexamples by considering the presence of AB as a blocking condition for AE removal.

## R09-008

When the action is K3, the next state is the before state with all tracks between station B and any station not in the inspection pair BE removed. This rule applies when the track between B and such a station exists, and other tracks remain unchanged.

## R09-009

Pressing K2 removes the CD track if it exists in the before state. The condition is that CD is present in the before state, and the next state is the before state with CD removed. If CD is absent, the action has no effect.
