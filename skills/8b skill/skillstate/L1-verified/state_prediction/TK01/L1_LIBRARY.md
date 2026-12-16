# L1 Skill Library

## TK01-001

When the action is V3 and the third tank (C) is less than the fourth tank (D), the next state is computed by subtracting 1 from tank A, leaving B unchanged, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if they go below zero.

## TK01-002

When the action is V1 and the level of tank A is less than tank B (A < B), the next state is calculated by subtracting 1 from A, adding 1 to B, subtracting 1 from C, and leaving D unchanged. If A is not less than B, the rule does not apply and other cases remain open.

## TK01-003

When the action is V2 and the level of tank B is less than tank C (B < C), the next state is calculated by applying a delta of [0, -1, +1, -1] to the before state, ensuring no value drops below zero. This rule applies specifically to the observed effect where B decreases by 1, C increases by 1, and D decreases by 1, while A remains unchanged. Other conditions are not specified and remain uncertain.

## TK01-004

When the action is V3 and the level of tank C equals the level of tank D, the next state is calculated by incrementing tank D by 1 while leaving tanks A, B, and C unchanged. This applies specifically when the comparison between C and D is EQUAL, resulting in a level delta of [0, 0, 0, 1].

## TK01-005

When the action is V2 and the level of tank B equals the level of tank C, the next state is computed by increasing tank C by 1 while keeping tanks A, B, and D unchanged.

## TK01-006

When the action is V1, the next state depends on the comparison between tanks A and B. If A equals B, B increases by 1. If A is less than B, A decreases by 1, B increases by 1, and C decreases by 1. If A is greater than B, A increases by 1, B remains unchanged, and C increases by 1. This rule ensures consistency with both observed examples and counterexamples, applying the same delta vector to all four tanks based on the comparison case.

## TK01-007

When the action is V2, the delta vector depends on the comparison between B and C. If B > C (HIGH), the delta is [0,1,0,1]. If B == C (EQUAL), the delta is [0,0,1,0]. If B < C (LOW), the delta is [0,-1,1,-1]. The condition is based on the comparison between B and C in the before state.

## TK01-008

When the action is V1 and the before state has A > B, the next state is calculated by adding 1 to A, 0 to B, 1 to C, and 0 to D. If any resulting level is below zero, set it to zero. If the condition A > B is not met, the rule does not apply and the next state is not determined by this rule. The rule only governs the specified update when A > B. Other cases remain unspecified and may follow different logic. The skill's rule is consistent with all positive examples where A > B and does not contradict any of them. Counterexamples where A ≤ B are not relevant to this rule, as the rule only applies when A > B. The rule's validity is confirmed by the 22 consistent examples and absence of contradictions within its scope. The uncertain case involves scenarios where the condition is not met, leaving the outcome open to other rules or unspecified behavior. The rule's exact update is [A+1, B, C+1, D].

## TK01-009

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is [A+1, B, C+1, D].
