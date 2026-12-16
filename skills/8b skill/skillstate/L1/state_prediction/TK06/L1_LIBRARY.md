# L1 Skill Library

## TK06-001

When the action is V1 and the level of tank A is less than the level of tank B (A < B), the next state is computed by decreasing A by 1 and leaving B, C, and D unchanged. This rule applies specifically to the observed effect where the level delta is [-1, 0, 0, 0], and other cases are left open.

## TK06-002

When the action is V1 and the comparison between tanks A and B is EQUAL (A == B), the next state is calculated by decreasing tank B and C by 1 each, while tanks A and D remain unchanged. This applies specifically when A and B are equal before the action, ensuring the delta [0, -1, -1, 0] is applied to all four tanks simultaneously.

## TK06-003

When the action is V2 and the level of tank B exceeds tank C (B > C), the next state is computed by incrementing tank C by 1 and decrementing tank D by 1, ensuring D does not drop below 0. All other tanks remain unchanged. This rule applies exclusively to this condition, leaving other cases unspecified.

## TK06-004

When the action is V2 and the comparison between tanks B and C is HIGH (B > C), the next state is calculated by adding 1 to tank C's level while leaving all other tanks unchanged. This rule applies specifically to the case where B exceeds C, and the valve's effect is to increment C by 1, with no changes to A, B, or D.

## TK06-005

When action V3 is applied and tank C's level is higher than tank D's level (C > D), the next state is calculated by adding [0, 1, -1, 1] to the before state, clamping each value to at least 0. This rule applies exclusively to the condition where C > D, leaving other comparison cases unaddressed.

## TK06-006

When the action is V3, the next_state is calculated by increasing the B tank by 1 and decreasing the D tank by 1, clamping all values to zero if they become negative. This rule applies universally for all before states with V3 as the action, as the level_delta consistently shows [0,1,0,-1] across all transitions, indicating a fixed change pattern for B and D regardless of their initial values.

## TK06-007

When the action is V2 and tank B's level is less than tank C's level, the next state is calculated by increasing tank A by 1, leaving tank B unchanged, decreasing tank C by 1, and decreasing tank D by 1.

## TK06-008

When the action is V1 and the before state has A greater than B, the next state is calculated by adding 1 to A, leaving B unchanged, subtracting 1 from C, and adding 1 to D.

## TK06-009

When the action is V2 and the levels of tanks B and C are equal, the next state is calculated by increasing tank A by 1 while leaving tanks B, C, and D unchanged.

## TK06-010

When the action is V3 and the level of tank C equals the level of tank D, the next state is computed by adding 1 to tank A's level and leaving the other tanks unchanged, with all values clamped to zero or higher.
