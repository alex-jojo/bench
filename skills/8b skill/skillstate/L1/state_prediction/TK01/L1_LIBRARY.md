# L1 Skill Library

## TK01-001

When the action is V3 and the third tank (C) is less than the fourth tank (D), the next state is computed by subtracting 1 from tank A, leaving B unchanged, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if they go below zero.

## TK01-002

When the action is V1 and the level of tank A is less than tank B (A < B), the next state is calculated by subtracting 1 from A, adding 1 to B, subtracting 1 from C, and leaving D unchanged. If A is not less than B, the rule does not apply and other cases remain open.

## TK01-003

When the action is V2 and the level of tank B is less than tank C (B < C), the next state is calculated by applying a delta of [0, -1, +1, -1] to the before state, ensuring no value drops below zero. This rule applies specifically to the observed effect where B decreases by 1, C increases by 1, and D decreases by 1, while A remains unchanged.

## TK01-004

When the action is V3 and the level of tank C equals the level of tank D, the next state is calculated by incrementing tank D by 1 while leaving tanks A, B, and C unchanged. This applies specifically when the comparison between C and D is EQUAL, resulting in a level delta of [0, 0, 0, 1].

## TK01-005

When the action is V2 and the level of tank B equals the level of tank C, the next state is computed by increasing tank C by 1 while keeping tanks A, B, and D unchanged.

## TK01-006

When the action is V1 and the level of tank A equals the level of tank B, the next state is computed by increasing tank B by 1 while leaving other tanks unchanged. Otherwise, the rule does not apply, and the next state remains as before.

## TK01-007

When the action is V2, the next state is calculated by adding 1 to the B tank and 1 to the D tank, while keeping A and C unchanged. This rule applies when the before state has B and D levels such that opening V2 results in their respective increases by 1, with no changes to A and C. The delta vector is [0,1,0,1], and the condition is always met for this action.

## TK01-008

When the action is V1 and the before state has A > B, the next state is calculated by adding 1 to A, 0 to B, 1 to C, and 0 to D. If any resulting level is below zero, set it to zero.

## TK01-009

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is [A+1, B, C+1, D].
