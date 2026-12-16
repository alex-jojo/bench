# L1 Skill Library

## TK08-001

When the action is V2 and the level of tank B equals the level of tank C in the before state, the next state is calculated by subtracting 1 from tanks A and B, while tanks C and D remain unchanged. This rule applies specifically when B and C are equal, leaving other cases unspecified.

## TK08-002

When the action is V3 and the level of tank C is less than tank D (C < D), the next state is calculated by decreasing A by 1, leaving B unchanged, decreasing C by 1, and increasing D by 1. If any resulting level is negative, it is set to zero. This rule applies exclusively to the condition where C < D; other cases are left unspecified.

## TK08-003

When the action is V3 and the level of tank C is greater than tank D, the next state is computed by decreasing tank A and D by 1, while tanks B and C remain unchanged. Otherwise, the state remains the same.

## TK08-004

When the action is V3 and the before state has C < D, the next_state is computed by subtracting 1 from A (with a minimum of 0), leaving B and C unchanged, and adding 1 to D (with a minimum of 0).

## TK08-005

When the action is V2 and the before state has B > C, the next state is computed by subtracting 1 from A, adding 1 to B, subtracting 1 from C, and leaving D unchanged. This rule applies exclusively to the specified condition, ensuring all four tank levels are adjusted simultaneously based on the comparison between B and C before the valve opens.

## TK08-006

When the action is V2 and the level of tank B is higher than tank C, the next state is calculated by decreasing tank A by 1, increasing tank B by 1, and leaving tanks C and D unchanged. This rule applies specifically to the condition where B > C, and other cases are left open.

## TK08-007

When the action is V2 and the level of tank B is less than tank C (B < C), the next state is calculated by decreasing B by 1 while keeping A, C, and D unchanged. This applies specifically when the before state satisfies B < C, ensuring the delta [0, -1, 0, 0] is applied to all four tanks simultaneously.

## TK08-008

When the action is V1, the next state is determined by subtracting 1 from tank B and adding 1 to tank D, while tanks A and C remain unchanged. This applies regardless of the comparison between A and B, as all observed transitions for V1 show consistent deltas of [0, -1, 0, +1]. The rule assumes the valve's effect is fixed for V1, with no variation based on the initial comparison case between tanks A and B.

## TK08-009

When the action is V3 and the level of tank C is less than tank D (before[2] < before[3]), the next state is calculated by decreasing C by 1 and increasing D by 1, while tanks A and B remain unchanged. Otherwise, the rule does not apply.

## TK08-010

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is calculated by applying a delta of [0, 0, 0, -1] to all four tanks, clamping any resulting level below zero to zero.

## TK08-011

When the action is V2 and the before state has B > C, the next state is calculated by increasing B by 1, decreasing C by 1, and leaving A and D unchanged. This rule applies specifically to the condition where B exceeds C, with other scenarios left unspecified.

## TK08-012

When the action is V1 and the level of tank A is greater than tank B, the next state for tanks A, B, C, D will be [A, B+1, C, D].

## TK08-013

When the action is V1 and the before state has A equal to B, the next state is [A+1, B-1, C-1, D].

## TK08-014

When the action is V3 and the levels of tanks C and D are equal, the next state is A increases by 1 while B, C, and D remain unchanged. This rule applies specifically to the condition where C equals D, and other scenarios are left unspecified.
