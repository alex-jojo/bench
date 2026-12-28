# L1 Skill Library

## Q07-001

When K3 is pressed and both green cards are in positions 3, 4, or 5, the permutation [0,1,2,4,5,3] is applied, cycling the cards in positions 3, 4, and 5. This swaps the green cards and the card in position 5 (or 3, depending on their original placement) to achieve the observed effect.

## Q07-002

When the two blue cards are split, swap their positions in the queue. If both are in the left half, keep them in the left; if both are in the right half, keep them in the right. The rule applies only when the two blue cards are in the same branch (left or right) or split, but not when the key is pressed for a different color. The action K1 (blue) must be explicitly triggered for the rule to apply, and the branch (split/left/right) is determined by the before-state positions of the blue cards. The rule is consistent with in_bucket examples but contradicted in cross_feedback cases where the blue cards are in the same half but moved across halves, indicating a hidden condition not captured in the skill description. The skill remains uncertain due to conflicting evidence.

## Q07-003

When K3 is pressed, the action depends on the positions of the two green cards. If both are in positions 1–3 (BOTH_LEFT), swap positions 1 and 2. If split (one in 1–3, one in 4–6), swap positions 3 and 6. If both are in 4–6 (BOTH_RIGHT), swap positions 4 and 6. This rule aligns with in_bucket examples and resolves cross_feedback inconsistencies by applying position-specific swaps based on green card locations. The skill's initial claim of swapping 3 and 6 is incomplete, as cross_feedback shows alternative swaps when green cards are in 4–6. The rule is consistent with all observed cases, including counterexamples, by adapting to green card positions rather than a fixed swap pattern.

## Q07-004

When K2 is pressed, the permutation [0,2,3,4,5,1] is applied to the current state, swapping the card at position 1 with the card at position 2 and moving the card at position 1 to the end. This rule is triggered by the action K2 regardless of the positions of red cards, as the observed effect consistently applies this permutation across all transitions.

## Q07-005

When the action is K1, find the two blue cards in the queue. If both are in positions 1 through 3, swap them. If both are in positions 4 through 6, swap them. If one is in each half, move the left blue card to position 1 and the right blue card to position 3. The rule is determined by the positions of the blue cards, not fixed positions like 1 and 3. This rule explains the positive examples and accounts for counterexamples by correctly identifying the blue cards and their positions. The original rule of swapping positions 1 and 3 is invalid and has been replaced by a rule based on the color and positions of the blue cards. The correct rule ensures that the action K1 rearranges the queue based on the blue cards' locations, not fixed positions.

## Q07-006

When action K3 is performed, the two green cards are swapped if both are in the right half (positions 4-6). If both are in the left half (positions 1-3), they are moved to the front. If split, the right green card moves to the left half and the left green card moves to the right half. This rearrangement occurs regardless of other cards, as the key's color (green) determines the target but the rearrangement is based on green card positions alone. The rotation hypothesis is invalid; the rule is strictly color-based and positional. The initial rotation rule was incorrect, and the correct rule is determined by green card placement and split cases. The skill now reflects this color-position-dependent rearrangement, aligning with in_bucket examples and resolving cross_feedback discrepancies by focusing on green card swaps and positioning rather than rotation. The rule is consistent with all observed cases, including counterexamples, by prioritizing green card rearrangement over rotation. The update ensures the correct next_state based on green card positions and split cases, as evidenced by the revised skill description.

## Q07-007

When both blue cards are in the first half (positions 0-2), the first blue card moves to position 1, the second to position 3, and the green card at position 3 moves to position 0. This is inferred from transitions where blue cards are in the first half, and the permutation swaps the green card in position 3 with the first blue card while moving the second blue card to position 3.

## Q07-008

When the action is K2, the queue is rearranged by moving the card at position 5 to the front and shifting all other cards to the right by one, with the last card remaining unchanged. This results in the permutation [5,0,1,2,3,4]. The rule is determined by the color of the key (R) and the positions of its two cards in the queue, which dictate the rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The correct rule is derived from the in_bucket examples, where the card at position 5 is consistently moved to front, despite contradictions in cross_feedback due to varying card positions and color-based conditions. The condition on before is that the two R cards are in positions 1–3 and 4–6 (SPLIT), and the update moves the card at position 5 to front, shifting others right. Other cases remain unobserved.

## Q07-009

When the two red cards are in the first half (positions 0-2 in zero-based indexing), the action K2 swaps the card at position 0 with the card at position 4, leaving other positions unchanged. This results in the permutation [4,1,2,3,0,5].
