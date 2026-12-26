# L1 Skill Library

## R02-001

When the action is K1 and the inspection pair AB is not present in the before state (i.e., A and B are disconnected or indirectly connected), pressing K1 adds the track AB to the map. This rule applies if the before state does not contain AB; the edit operation is to add AB, leaving all other tracks unchanged.

## R02-002

When the action is K2 (inspection pair CD), if the stations C and D are disconnected (no direct or indirect route), pressing the button adds the track BC. This rule applies because in all observed transitions, the inspection pair CD was disconnected before the press, and the effect was adding BC, indicating that the action targets BC when CD is disconnected.

## R02-003

When action K3 is performed, if stations B and E are disconnected (no route exists between them), the track BE is added to the map. This condition is tested by checking whether B and E are not connected in the before state, and if true, the exact update is to add the track BE to the list of existing tracks, leaving all other tracks unchanged. The counterexample shows that when B and E are already connected (BE present), the rule does not apply, and unrelated changes (e.g., removing AE) may occur without violating the rule’s scope.

## R02-004

When action K1 is pressed, the track CD is added to the state regardless of the existing tracks, as all observed transitions show CD being added without removing or modifying other tracks. The inspection pair AB does not influence the edit in these cases, suggesting a rule that K1 unconditionally adds CD.

## R02-005

When the inspection pair for action K3 (BE) is indirectly connected, pressing K3 adds the track DE. This rule applies because all observed transitions show that DE is added only when BE is indirectly connected, and no other changes occur. The condition is testable by checking if BE has no direct track but is connected via other stations, and the operation is to add DE to the track map.

## R02-006

When the action is K2 and the relationship between C and D is indirect, pressing the button removes the track AD if it exists. This is confirmed by positive examples where AD is removed when C/D are indirectly connected, while counterexamples involve disconnected or directly connected C/D pairs, where the rule does not apply. The condition separates valid cases (indirect C/D) from invalid ones (disconnected or direct C/D), ensuring AD removal only when the relationship is indirect. Unobserved cases, like when C/D are disconnected, remain open as they fall outside the rule's scope.

## R02-007

When the inspection pair for K3 (BE) is directly connected (i.e., BE exists in the before state), pressing K3 removes the track AE if it is present. This rule applies because the presence of BE (a direct connection) triggers the removal of AE, as observed in transitions where AE was present and subsequently removed upon K3 activation, while states without AE remain unchanged.

## R02-008

When action K2 is pressed, if the inspection pair CD is present (direct) in the before state, remove CD from the track list. This applies only to cases where CD exists in the before state, as observed in transitions where CD is consistently removed upon pressing K2, with all other tracks remaining unchanged. Counterexamples involve scenarios where CD is absent in the before state but other tracks are altered, which are not governed by this rule.

## R02-009

When the inspection pair AB is disconnected (no route between A and B), pressing K1 removes the track CE from the map if it exists. Otherwise, no change occurs.
