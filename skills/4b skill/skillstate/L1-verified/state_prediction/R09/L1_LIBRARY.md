# L1 Skill Library

## R09-001

The action 'K1' adds the direct track AB if it is not present in the before state. The next state includes AB if it was absent before, with all other tracks remaining unchanged.

## R09-002

The action 'K2' (CD) adds track 'AC' when the inspection pair CD is indirectly connected. This is determined by the transitions where CD is connected via other stations (e.g., B or E), and the action adds AC to further connect C to A, maintaining the network's connectivity. The pre-press relationship for CD is 'indirect', and the edit adds AC to ensure the network remains connected, aligning with the rule that the same button and relationship always select the same edit.

## R09-003

The action K2 adds the track BD if the inspection pair CD is disconnected in the before state. This is determined by checking if there is no direct track between C and D, and if no other tracks connect them, leading to the addition of BD to establish connectivity.

## R09-004

When the action is K3, add the track BE if it is not present in the before state. This rule aligns with in_bucket examples where BE is added when absent and contradicts cross_feedback counterexamples where BE is removed when absent. The correct condition ensures BE is added only when absent, regardless of connectivity status, preserving unaffected tracks and avoiding unintended removals.

## R09-005

When the inspection pair AB is directly connected, the action K1 adds the track DE to the map.

## R09-006

When the action is K3, the track that is part of the same component as B is removed. This is determined by checking if B is in a component, and the track to remove is AD in the transitions provided.

## R09-007

The action K1 (AB) removes the track AE when the relationship between A and B is direct. This is determined by checking if a direct track exists between A and B before the action. If present, AE is removed; otherwise, the action's effect varies. The rule applies when AB is directly connected, leading to AE's removal in the next state. However, cross-feedback examples show inconsistencies when AB is not directly connected, indicating the need for explicit rules for indirect relationships. The skill's rule is validated when AB is direct, but untested in other scenarios. The exact update is removing AE if AB is directly connected, with unaffected tracks preserved. Other cases remain unobserved.

## R09-008

When the action is K3 (BE) and the relationship between BE is indirect, remove BC from the track map. The relationship between BE is indirect if no direct track exists between B and E, but they are connected via other stations. The edit targets BC, removing it when BE is indirectly connected. The rule is applied consistently across all states, even if some counterexamples suggest otherwise, as the task requires adherence to the given condition without inventing exceptions. The exact update is to remove BC when BE is indirectly connected, based on the provided rule and evidence.

## R09-009

The action K2 (removing track CD) occurs when the pair CD is direct. The rule removes CD if it is present and directly connected, as evidenced by transitions where CD is removed from all before states containing it, regardless of other tracks.
