# L1 Skill Library

## TK05-001

When the action is V1 and the levels of tanks A and B are equal, the next state is computed by decreasing tank A by 1 and leaving all other tanks unchanged. This rule applies specifically when A equals B, as observed in all provided transitions where V1 was opened, resulting in a level delta of [-1, 0, 0, 0].

## TK05-002

When the action is V2 and the level of tank B equals the level of tank C, the next state is calculated by decreasing tank A by 1, leaving tank B unchanged, increasing tank C by 1, and decreasing tank D by 1. If any resulting level is below zero, it is set to zero.

## TK05-003

When the action is V1 and the before state has A less than B, the next state is calculated by decreasing A by 1, increasing C by 1, and leaving B and D unchanged.

## TK05-004

When the action is V1 and the before state has A > B, the next_state is [max(0, A-1), max(0, B+1), C, max(0, D+1)]. All other cases are unobserved. The rule applies only when A > B, and C remains unchanged regardless of D's state. The cross_feedback examples do not contradict the rule because they involve cases where A ≤ B, which fall outside the rule's scope. The rule's effect is fully validated by the in_bucket examples, where A > B consistently leads to A-1, B+1, and D+1, with C unchanged. No exceptions or hidden conditions are inferred from the data. The skill's condition is precise and matches all positive examples without requiring additional assumptions.

## TK05-005

When V3 is activated and tank C's level exceeds tank D's, tanks B and D decrease by 1, while A and C remain unchanged. This rule applies exclusively to C > D scenarios; other cases are unspecified. The rule is consistent with positive examples but contradicted in cross-feedback when C ≤ D, as the effect doesn't apply, yet some cases show D increasing, which isn't covered by the rule. Uncertain cases occur when the condition isn't met, leaving outcomes unspecified. The rule is consistent with the provided examples but fails in scenarios where the condition isn't satisfied, highlighting the need for explicit rules for other cases. The update is: [A, B-1, C, D-1].

## TK05-006

When the action is V3 and the level of tank C is higher than tank D (before[C] > before[D]), the next state is computed by subtracting 1 from tank B and tank D, while leaving tanks A and C unchanged. This rule applies specifically to the observed effect where the delta is [0, -1, 0, -1], and other cases remain open.

## TK05-007

When action is V3 and before state has C < D, next_state[A] = before[A], next_state[B] = before[B] - 1, next_state[C] = before[C] + 1, next_state[D] = before[D] + 1. Otherwise, next_state[A] = before[A], next_state[B] = before[B] - 1, next_state[C] = before[C], next_state[D] = before[D] - 1. If the rule is not applicable, next_state[A] = before[A], next_state[B] = before[B], next_state[C] = before[C], next_state[D] = before[D].

## TK05-008

When the action is V3 and tanks C and D are equal, the next state increases D by 1. All other cases are unspecified.

## TK05-009

When the action is V2 and the level of tank B exceeds tank C (B > C), the next state is computed by increasing tank C by 1 while keeping tanks A, B, and D unchanged. This rule applies specifically to the condition where B > C, and other cases are left open.

## TK05-010

When the action is V2 and the level of tank B is less than tank C (B < C), the next state increases tank A and C by 1 while keeping B and D unchanged. This applies specifically when the comparison between B and C is LOW, resulting in a level delta of [1,0,1,0]. Other cases are left open. If B equals C or B exceeds C, the rule does not apply and the delta is unspecified. The skill's rule is validated by in_bucket examples where B < C, and cross_feedback examples where B is not less than C do not contradict the rule as they do not meet the condition. The counts show 27 consistent cases and 0 contradictions, with 8 counterexamples from cross_feedback being invalid due to non-matching conditions. The rule remains valid for the specified condition, with other cases left unspecified. The JSON reflects the skill's rule and validation status based on provided evidence.
