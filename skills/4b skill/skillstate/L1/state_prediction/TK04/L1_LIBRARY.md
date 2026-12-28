# L1 Skill Library

## TK04-001

When action V1 is applied and the comparison between tanks A and B is EQUAL (i.e., before[A] == before[B]), the next state is computed by subtracting 1 from tank A, leaving tank B unchanged, adding 1 to tank C, and leaving tank D unchanged. This rule applies specifically to the EQUAL comparison case between A and B.

## TK04-002

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is calculated by applying a delta of [0, -1, 0, 1] to all four tanks. This results in tank B decreasing by 1 and tank D increasing by 1, while tanks A and C remain unchanged. The rule applies specifically to cases where C > D, and the delta is determined by this comparison.

## TK04-003

When V2 is opened and tank B is lower than tank C (comparison_case is LOW), tank D increases by 1. The other tanks remain unchanged. This is determined by the consistent delta [0,0,0,1] across all observed transitions where B < C.

## TK04-004

When action V3 is applied and the levels of tanks C and D are equal, the next state is computed by increasing tank D by 1 while leaving all other tanks unchanged. This rule is derived from the consistent pattern in observed transitions where C and D are equal before the action, leading to a delta of [0,0,0,1] for D.

## TK04-005

When action V1 is applied and tank A's level is less than tank B's level (A < B), the next state increases tank B by 1 while leaving all other tanks unchanged. This is determined by comparing A and B before the action, with the delta [0,1,0,0] applied to all four tanks, clamped to zero if negative.

## TK04-006

When V2 is opened, tanks B and C each increase by 1, while tanks A and D remain unchanged. This applies regardless of the initial comparison between B and C, as the delta is consistently [0,1,1,0] across all observed examples.

## TK04-007

When V2 is opened and tank B's level is greater than tank C's level, increment tank A by 1, decrement tank B by 1, increment tank C by 1, and leave tank D unchanged. All values are clamped to zero if negative.

## TK04-008

When V1 is opened and the before state has A > B (HIGH), the next state is computed by adding 1 to A, 0 to B, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if negative.

## TK04-009

When V3 is opened and tank C is less than tank D (C < D), the levels are updated by adding 1 to tank A, 0 to tank B, 1 to tank C, and subtracting 1 from tank D. All levels are clamped to zero if negative.
