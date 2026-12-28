# L1 Skill Library

## TK02-001

When V3 is activated and tanks C and D are equal, subtract 1 from A and B, add 1 to C, and leave D unchanged.

## TK02-002

When V3 is opened and tank C is less than tank D, subtract 1 from tank A, 0 from tank B, subtract 1 from tank C, and 0 from tank D. All updates apply simultaneously, with negative values clamped to zero.

## TK02-003

When V1 is opened and tank A's level is higher than tank B's level (HIGH), the next state is computed by subtracting 1 from A, leaving B unchanged, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if negative.

## TK02-004

When the action is V2, the next state is determined by subtracting 1 from tank A (index 0) and leaving tanks B, C, and D unchanged, regardless of the comparison between tanks B and C before the action.

## TK02-005

When V3 is opened and tank C's level is less than tank D's level (C < D), the delta applied to all tanks is [-1, 0, 0, 0]. The next state is calculated by adding this delta to each tank's level, ensuring no value is below zero.

## TK02-006

When V2 is opened and tank B's level is less than tank C's level (B < C), the next state is determined by applying a delta of [-1, 1, 0, 1] to all four tanks. This results in tank A decreasing by 1, tank B increasing by 1, tank C remaining unchanged, and tank D increasing by 1. All values are clamped to zero if negative.

## TK02-007

When V3 is opened and tank C's level is lower than tank D's level (C < D), tank C decreases by 1, while all other tanks remain unchanged. This is determined by comparing C and D before the valve action, with the delta vector [0, 0, -1, 0] applied exclusively to tank C in this case.

## TK02-008

When V2 is activated and the comparison between tanks B and C is HIGH (B > C), the water levels remain unchanged. The delta for all tanks is [0,0,0,0], resulting in no net change to the state.

## TK02-009

When action V2 is applied and the before state has B equal to C, the next state is computed by adding [0, 0, 1, -1] to the tanks, clamping to zero if negative. This rule applies specifically when B and C levels are equal, as observed in all examples.

## TK02-010

When V3 is opened and tank C is higher than tank D (C > D), tank C increases by 1 while tanks A, B, and D remain unchanged. The next state is calculated by adding [0, 0, 1, 0] to the before state, ensuring no tank level goes below zero.

## TK02-011

When action V2 is opened and the comparison between tanks B and C is LOW (B < C), the delta is [0,1,0,1], increasing B by 1, D by 1, and leaving A and C unchanged. This applies universally for all before states where B < C, with next_state calculated as max(0, before[i] + delta[i]).

## TK02-012

When the action is V1 and tanks A and B are equal, the next state is calculated by adding 1 to A, leaving B unchanged, leaving C unchanged, and subtracting 1 from D. All values are clamped to zero if negative.

## TK02-013

When V1 is opened and tank A is less than tank B (LOW), tank A increases by 1, while tanks B, C, and D remain unchanged.
