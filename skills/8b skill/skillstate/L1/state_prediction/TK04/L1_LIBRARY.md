# L1 Skill Library

## TK04-001

When the action is V1 and the levels of tanks A and B are equal, the next state is calculated by decreasing tank A by 1, increasing tank C by 1, and leaving tanks B and D unchanged. This rule applies specifically to the condition where A equals B before the action, and other cases are left unspecified.

## TK04-002

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is calculated by subtracting 1 from tank B, adding 1 to tank D, and leaving tanks A and C unchanged. This applies uniformly across all cases where the initial C level exceeds D, ensuring consistent delta values of [0, -1, 0, +1] for all four tanks.

## TK04-003

When the action is V2, the next state's fourth tank (D) increases by 1, while all other tanks remain unchanged. This applies unconditionally based on the observed transitions where D always increments by 1 regardless of the before state, indicating a direct +1 delta for D.

## TK04-004

When the action is V3 and the levels of tanks C and D are equal, the next state increases tank D by 1 while keeping all other tanks unchanged.

## TK04-005

When the action is V1 and the before state has A < B, the next state is [A, B+1, C, D]. Otherwise, the rule does not apply.

## TK04-006

When the action is V2 and the level of tank B equals the level of tank C, the next state is calculated by adding 1 to tanks B and C while leaving tanks A and D unchanged. All other cases are left open.

## TK04-007

When the action is V2 and the level of B is greater than C, the next state is calculated by increasing A by 1, decreasing B by 1, increasing C by 1, and leaving D unchanged. This applies when B > C, ensuring the delta vector [1, -1, 1, 0] is applied to all tanks simultaneously.

## TK04-008

When the action is V1 and the comparison between tanks A and B is HIGH (A > B), the next state is calculated by adding 1 to tank A, leaving B unchanged, subtracting 1 from tank C, and adding 1 to tank D. This rule applies specifically when A > B, as all observed examples satisfy this condition.

## TK04-009

When the action is V3 and the before state has tank C's level less than tank D's level, the next state is calculated by increasing tank A by 1, leaving tank B unchanged, increasing tank C by 1, and decreasing tank D by 1.
