# L1 Skill Library

## TK02-001

When the action is V3 and the comparison between tanks C and D is EQUAL (i.e., C == D), the next state is computed by decreasing A and B by 1, increasing C by 1, and leaving D unchanged.

## TK02-002

When the action is V3, the next state is [A-1, B, C-1, D]. This rule applies when the comparison between C and D is LOW, as observed in all transitions. The delta is determined by the fixed change vector for V3 in this comparison case.

## TK02-003

When the action is V1 and the level of tank A is higher than tank B (A > B), the next state is calculated by subtracting 1 from A, leaving B unchanged, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if negative.

## TK02-004

When the action is V2 and tank B's level is higher than tank C's level (B > C), the next state is [A-1, B, C, D]. This rule applies specifically when B > C, as all observed transitions with V2 action show a -1 change in A while B, C, and D remain unchanged.

## TK02-005

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is calculated by decreasing tank A by 1 and leaving other tanks unchanged. This is because the valve V3's effect, triggered by the LOW comparison case, applies a delta of [-1, 0, 0, 0] to all four tanks, with tank A being the only one affected by this change vector.

## TK02-006

When the action is V2 and the level of tank B is less than the level of tank C, the next state is calculated by decreasing tank A by 1, increasing tank B by 1, leaving tank C unchanged, and increasing tank D by 1. All values are clamped to zero if they become negative.

## TK02-007

When the action is V3 and the level of tank C is less than tank D, the next state is calculated by decreasing tank C by 1 and leaving all other tanks unchanged.

## TK02-008

When the action is V2 and the level of tank B exceeds tank C (B > C), the next state remains unchanged as the level delta is [0,0,0,0].

## TK02-009

When the action is V2 and the levels of tanks B and C are equal, the next state is computed by adding 0 to tank A, 0 to tank B, 1 to tank C, and -1 to tank D, ensuring no level drops below zero.

## TK02-010

When the action is V3 and the level of tank C is higher than tank D, the next state increases tank C by 1, leaving other tanks unchanged.

## TK02-011

When the action is V2 and the comparison case between B and C is LOW (B < C), the next state is calculated by adding 0 to A, 1 to B, 0 to C, and 1 to D.

## TK02-012

When the action is V1 and tanks A and B are equal, the next state is [A+1, B, C, D-1]. This rule applies when the comparison between A and B is EQUAL, and the delta vector [1,0,0,-1] is applied to all four tanks simultaneously, ensuring no tank falls below zero.

## TK02-013

When the action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is [before[0]+1, before[1], before[2], before[3]]. This rule applies consistently across all observed transitions where A < B, increasing A by 1 while leaving B, C, and D unchanged.
