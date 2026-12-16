# L1 Skill Library

## TK12-001

When the action is V1 and the before state has A equal to B, the next state is [A-1, B, C, D]. Otherwise, the rule does not apply.

## TK12-002

When action is V1 and A > B, the next state is [max(0, A-1), B, max(0, C+1), max(0, D-1)].

## TK12-003

When the action is V1 and tank A is less than tank B, the next state is calculated by subtracting 1 from tank A, leaving tank B unchanged, adding 1 to tank C, and leaving tank D unchanged.

## TK12-004

When the action is V2 and tank B's level is less than tank C's level, the next state increases tank C by 1 and decreases tank D by 1, while tanks A and B remain unchanged. All values are clamped to zero if they go below zero.

## TK12-005

When the action is V1 and the level of tank A is less than tank B (A < B), the next state is calculated by increasing tank C by 1, while tanks A, B, and D remain unchanged.

## TK12-006

When the action is V2 and the levels of tanks B and C are equal, the next state is calculated by increasing tank C by 1 while leaving the other tanks unchanged.

## TK12-007

When the action is V3 and the levels of tanks C and D are equal (before[2] == before[3]), the next state increases tank C by 1 while keeping all other tanks unchanged. For other conditions, the rule does not apply.

## TK12-008

When the action is V3 and the level of tank C is greater than tank D, the next state is computed by increasing tank B by 1 and decreasing tank C by 1, while tanks A and D remain unchanged.

## TK12-009

When the action is V2 and the level of tank B exceeds that of tank C (B > C), the next state is calculated by increasing tank A by 1, decreasing tank B by 1, leaving tank C unchanged, and decreasing tank D by 1. This rule applies consistently across all observed transitions where the condition B > C holds, ensuring the delta vector [1, -1, 0, -1] is applied to all four tanks simultaneously.

## TK12-010

When the action is V3 and the before state has tank C less than tank D, the next state is calculated by adding 1 to tanks A and B, subtracting 1 from tank C, and leaving tank D unchanged.
