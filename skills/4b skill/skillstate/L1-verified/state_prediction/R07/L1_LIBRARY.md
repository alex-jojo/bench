# L1 Skill Library

## R07-001

When the inspection pair AB is disconnected (no direct track between A and B), pressing K1 adds the track AC. All other tracks remain unchanged. The edit is determined solely by the relationship of the inspection pair, not other tracks or states. If AB is connected, the rule does not apply, and the action's effect is undefined by the skill's rule. The skill's examples only specify the effect for AB being disconnected, and other cases are left unobserved or unverified. The rule is strictly conditional on AB's state, with no exceptions or additional criteria provided in the task context. The skill's rule is valid for the in_bucket examples where AB is disconnected, but counterexamples (e.g., AB connected) are not covered by the rule, as the skill does not define K1's edit for connected AB. The exact update is to add AC when AB is disconnected, with no changes to other tracks.

## R07-002

When the inspection pair CD is disconnected, pressing K2 adds the track BE to connect them indirectly through other stations.

## R07-003

When the action is K3, check if the before state contains the track BE. If BE is absent, add it to the state. If BE is present, leave it unchanged. The edit exclusively targets the track BE, not other tracks (e.g., DE), regardless of their presence or absence. This rule applies strictly to the inspection pair BE, ensuring no other tracks are modified during the action.

## R07-004

The action K1 adds the track CE when the inspection pair AB is directly connected, as verified by the consistent presence of AB in all pre-press states where CE is added.

## R07-005

When the inspection pair BE is disconnected (no direct track and no indirect path), the action K3 adds the track DE. If BE is connected (directly or indirectly), K3 does not add DE. The action's effect depends solely on the pre-press connectivity of BE, not other tracks or states.

## R07-006

When the inspection pair BE is directly connected, the action K3 removes the track AB. Otherwise, the action K3 adds the track BE if it is not already present. This rule is validated by the in_bucket examples where BE is directly connected, and the cross_feedback counterexamples where BE is disconnected or indirectly connected, leading to BE being added instead of AB being removed. The condition on 'before' is that BE must be directly connected, and the exact update is to remove AB. Other cases remain unobserved and open.

## R07-007

When the action is K2 (CD), the system removes the track AD from the map if it exists in the current state, leaving all other tracks unchanged.

## R07-008

The action K1 removes the track BD from the map if it is present in the before state. The rule is triggered when BD exists in the current state, resulting in its removal and the next state excluding BD. However, this rule is inconsistent with several counterexamples where BD remains present after the action, indicating a need for refinement. The correct rule must ensure that BD is removed only when explicitly present and no other conditions are met, aligning with the in_bucket examples while addressing the cross_feedback contradictions by verifying BD's presence and absence in the before state before applying the action. The exact update is to remove BD if it exists in the before state, preserving other tracks unaffected. This rule separates the groups by ensuring BD's presence in the before state triggers its removal, while other cases remain unobserved.

## R07-009

When the action is K2, remove the track CD if it exists in the current state. Otherwise, leave it unchanged. The next state includes all tracks from the before state except CD, which is removed if present.
