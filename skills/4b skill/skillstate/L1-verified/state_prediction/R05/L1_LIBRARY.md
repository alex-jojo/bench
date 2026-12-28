# L1 Skill Library

## R05-001

When the action is K1, the track AB is added to the map. The pre-press relationship for AB is 'disconnected' if it is not present, and 'direct' if it is already present. The exact update is adding AB to the map, regardless of prior presence. Cross-feedback counterexamples show DE being added in some states, indicating ambiguity in the rule's scope. The condition on before is that AB must be the inspection pair (K1), and the update is adding AB. Other cases remain open due to conflicting evidence in cross-feedback. The rule applies consistently when AB is the inspection pair, but unobserved cases may involve additional edits not specified in the task guide.

## R05-002

When the inspection pair CD is indirectly connected (i.e., connected through another station), pressing K2 adds the track BC. This is determined by checking if C and D are reachable via a path other than a direct track in the before state.

## R05-003

The action K3 adds the track CE if the inspection pair BE is disconnected (no direct track between B and E). Otherwise, it removes the track BE. This rule aligns with cross_feedback examples where BE is disconnected and CE is added, and where BE is connected and BE is removed. The revised rule resolves conflicts in counterexamples by prioritizing CE addition when BE is disconnected, while consistently removing BE when connected. The exact update is to add CE when BE is disconnected and remove BE when connected, preserving unaffected tracks. This ensures consistency with observed outcomes and task requirements.

## R05-004

When the inspection pair BE is disconnected, the action K3 adds the track CE to the map.

## R05-005

The action K1 adds the track DE if the inspection pair AB is directly connected (i.e., AB is present in the before state). If AB is not directly connected (i.e., AB is absent or disconnected), K1 adds the track AB instead of DE. This rule applies consistently across all states, with no exceptions, as evidenced by the in_bucket and cross_feedback examples.

## R05-006

The action K1 (AB) removes the track AC if it exists in the current state. Before the action, the inspection pair AB is classified as disconnected because there is no direct track between A and B, and no other tracks connect them. The rule is: if the track AC is present, remove it; otherwise, no change. This applies when the inspection pair AB is disconnected.

## R05-007

When action K2 is pressed, if AE exists in the current state, it is removed. Otherwise, BC is added. This rule is derived from in_bucket examples where AE removal matches the skill's scope, while cross_feedback counterexamples show BC addition when AE is absent, violating the original rule's 'no change occurs' claim. The condition on before is AE's presence, with the exact update being AE removal if present or BC addition if absent. Other cases remain unobserved.

## R05-008

When the action K3 is performed, if the track BD is present in the before state, it is removed. The relationship for the inspection pair BE is indirect when BD is present, and the action removes BD.

## R05-009

The action K2 removes the track CD from the map if and only if it is present in the before state. The rule applies exclusively when CD exists in the current track list, ensuring removal occurs only when CD is explicitly present. Counterexamples in cross_feedback fail because they lack CD in the before state, violating the condition that triggers the action. The rule is consistent with in_bucket examples and rejects invalid cases where CD is absent. The exact update is: if CD is in 'before', remove it from 'next_state'; otherwise, leave it unchanged. This preserves unaffected tracks and aligns with the skill's stated behavior.
