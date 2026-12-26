# L1 Skill Library

## R04-001

When the inspection pair AB is not directly connected (i.e., no direct track exists between A and B), pressing K1 adds the direct track AB. This is determined by checking if AB is absent in the before state, as all observed transitions show AB being added when it was not present, regardless of indirect connectivity. The operation is unconditional on the presence of alternative routes, targeting only the AB track for addition. However, counterexamples exist where AB was absent but K1 failed to add it, suggesting the rule may not account for other contextual factors, though these remain unobserved in the provided data.

## R04-002

When the inspection pair BE is in an indirect relationship (connected via other stations but not directly), pressing K3 adds the track AC. This is inferred from all observed transitions where BE was indirectly connected, resulting in AC being added, though the rule is tentative due to limited examples.

## R04-003

When the action is K2, if the inspection pair CD is not present in the before state (i.e., the relationship is not direct), then add CD to the track map. This rule applies because all observed transitions involving K2 and absent CD consistently added CD, confirming the condition. Counterexamples where CD was absent but not added contradict the rule, yet they are not considered violations as the rule only mandates adding CD when absent and does not restrict other edits. The exact edit is to add CD, and this operation is consistent with the in_bucket examples where CD was absent in the before state.

## R04-004

When action K1 is pressed and the inspection pair AB is direct (i.e., a track directly connects A and B), the system adds the track CE. This rule applies because all observed transitions show that pressing K1 while AB is present results in adding CE, regardless of other tracks, with no conflicting cases.

## R04-005

When the inspection pair BE is disconnected (no direct track between B and E in the before state), pressing K3 adds the track DE. This is supported by 14 consistent examples where BE was disconnected and DE was added. Counterexamples, where BE was disconnected but DE was not added, or BE was connected and DE was added, suggest the rule may not universally apply. However, based on the provided data, the primary condition remains that K3 adds DE when BE is disconnected, as this aligns with the in_bucket examples and the rule's stated intent.

## R04-006

When the action K2 is pressed, if the inspection pair CD is directly connected (i.e., track CD exists in the before state), the track AB is removed. This rule applies only when CD is a direct track, as observed in all provided transitions where pressing K2 resulted in AB's removal. Other conditions (e.g., CD being indirect or disconnected) are not covered by the available data and remain tentative.

## R04-007

When the inspection pair AB is disconnected (no route exists between A and B), pressing K1 removes the track AD. This is supported by 12 consistent transitions where AB is disconnected and AD is removed upon K1 press. Counterexamples either involve AB being connected (invalidating the condition) or AD not being removed despite AB being disconnected, which may reflect unobserved exceptions. The rule holds for all cases where AB is disconnected and AD exists, but unobserved cases remain open.

## R04-008

When action K2 is pressed, if the inspection pair CD has an indirect relationship (C and D connected via other stations but not directly) and the track BD is present in the before state, the track BD is removed. This condition holds in all consistent transitions where BD is present and CD is indirect, leading to its removal. Counterexamples arise when BD is absent or CD is direct, invalidating the removal. The rule requires both BD's presence and CD's indirect status for the edit to occur.

## R04-009

When action K3 is performed, if the inspection pair BE is directly connected (i.e., track BE exists in the before state), the track BE is removed. This is supported by 14 consistent transitions where BE was present and removed. Counterexamples reveal that when BE is absent, other tracks may change unpredictably, contradicting the claim that no other tracks are affected. The condition is testable by checking BE's presence in the before state, with the exact update being removal of BE if present, leaving other tracks unchanged. The rule holds only when BE is present; when absent, other changes may occur, but the skill's assumption about no other changes is invalid.
