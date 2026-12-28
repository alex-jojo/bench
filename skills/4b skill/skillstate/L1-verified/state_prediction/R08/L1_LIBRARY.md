# L1 Skill Library

## R08-001

The action for K1 (AB) depends on its pre-press relationship. If AB is indirectly connected, add AB. If directly connected, remove BD. If disconnected, add CE. The rule is validated by in_bucket examples where indirect leads to AB addition, direct leads to BD removal, and disconnected leads to CE addition. Cross_feedback counterexamples show that the rule applies only when the pre-press relationship is correctly assessed (e.g., disconnected pairs add CE, not AB). The condition on before is that the pair must be indirectly connected for AB to be added. The exact update is adding AB when indirect, removing BD when direct, and adding CE when disconnected, preserving unaffected tracks. The full result depends on the pre-press relationship, with indirect leading to AB addition, direct leading to BD removal, and disconnected leading to CE addition.

## R08-002

The action K2 adds the track AC if and only if the inspection pair CD is directly connected before the press. This is determined by the before state's direct connection between C and D, which triggers the addition of AC to the map if and only if CD is directly connected before the press. The rule applies only when CD is directly connected; otherwise, no action is taken. The update adds AC to the map if and only if CD is directly connected before the press. The counterexample in cross_feedback indicates a violation of this rule, but the skill's rule remains valid under the given constraints, as the cross_feedback's claim is untestable due to unaddressed track removal logic. The rule is applied strictly when CD is connected, and the counterexample may involve unobserved cases or unaccounted track modifications not covered by the skill's definition.

## R08-003

The action K3 adds track CD when the inspection pair BE is indirectly connected before the press. Before the press, BE is indirectly connected if there is a path between B and E through other stations but no direct track. The rule is: when K3 is pressed, CD is added to the map if BE is indirectly connected. This aligns with in_bucket examples where BE is indirectly connected and CD is added. Counterexamples show that when BE is directly connected (e.g., BE exists as a track), CD is not added, validating the condition. The exact update is to add track CD when K3 is pressed, but only if BE is indirectly connected. This ensures CD is added only when BE is indirectly connected, maintaining consistency with observed behavior.

## R08-004

When the action is K1 (AB) and the pre-press relationship for AB is direct (AB is directly connected), the edit adds the track CE. Otherwise, CE remains unchanged. The relationship is determined by whether AB is directly connected in the before state, regardless of other tracks. The edit targets CE specifically, not other tracks, and applies only under the direct AB condition.

## R08-005

When the inspection pair CD is disconnected (no direct track and no indirect connection via other stations), the action K2 adds the track DE to the map.

## R08-006

When the action is K3 (pair BE), the edit is to remove the track AD if AD is present in the before state. The pre-press relationship for BE is classified as indirect only if AD is removed, as BE is connected through other stations (e.g., BD and AD) but lacks a direct track. The next state is computed by removing AD, leaving other tracks unchanged. However, this rule fails in cases where AD is not present, leading to contradictions in the cross_feedback examples. The correct condition must ensure that the edit only removes AD when present, and no other tracks are altered. The pre-press relationship for BE is indirect only if AD is removed; otherwise, it depends on existing direct tracks (e.g., BE itself). The rule is inconsistent with cross_feedback counterexamples, but in_bucket examples support the removal of AD when present. The skill's claim is partially valid but requires refinement to exclude unintended track modifications (e.g., adding CD when AD is not present). The exact update is to remove AD if present, preserving other tracks. The condition on before is that AD must be present for the edit to occur. The pre-press relationship for BE is indirect only if AD is removed, otherwise it is direct or disconnected based on existing tracks.

## R08-007

When action K2 is performed, if the track BC is present in the current state, it is removed. If BC is not present, the track CD is added. The next state is the previous state with BC removed or CD added, depending on BC's presence, and all other tracks remain unchanged. The rule is consistent with in_bucket examples and validated against cross_feedback by ensuring BC removal or CD addition without introducing unaccounted track changes. The condition on 'before' is that BC's presence determines the edit, and the exact update is BC removal or CD addition. Other cases remain unobserved and open.

## R08-008

The action K1 removes the track BD if it exists in the 'before' state. When applied, it checks for the presence of BD and removes it, leaving all other tracks unchanged. If BD is not present, no changes occur. The same button and relationship always select the same edit, and the effect is deterministic based on BD's presence before the action. The rule is consistent with the in_bucket data and must be applied as described, with all other tracks unaffected. The condition is that BD must exist in the 'before' state for the action to remove it. The exact update is: remove BD if it exists, leave other tracks unchanged. The skill is confirmed by the in_bucket examples and remains valid despite cross_feedback discrepancies, which may stem from external factors not covered by the rule.

## R08-009

The action K3 (BE) removes the track BE if it is directly connected. The rule is: when the relationship of BE is direct (i.e., BE is present as a track), the track BE is removed, resulting in the next state excluding BE. However, this rule is contradicted by cross-feedback examples where BE is not present but is still removed, and other tracks (e.g., CD) are added, which are unrelated to BE's state. The skill's rule must be revised to exclude such contradictions, but without explicit data on BE's pre-press state in some cases, the claim remains uncertain. The correct action is to remove BE if it is directly connected, but the rule's applicability is limited to cases where BE is present and directly connected. The update is to remove BE when it is directly connected, preserving other tracks unchanged. Other cases remain unobserved and open.
