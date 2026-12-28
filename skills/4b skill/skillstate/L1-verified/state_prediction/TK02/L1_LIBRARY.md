# L1 Skill Library

## TK02-001

When V3 is activated and tanks C and D are equal, subtract 1 from A and B, add 1 to C, and leave D unchanged.

## TK02-002

When V3 is opened and tank C is less than tank D, subtract 1 from tank A, 0 from tank B, subtract 1 from tank C, and 0 from tank D. All updates apply simultaneously, with negative values clamped to zero.

## TK02-003

When V1 is opened, the next state depends on the comparison between A and B. If A > B (HIGH), A decreases by 1, C decreases by 1, D increases by 1. If A ≤ B (EQUAL or LOW), A increases by 1, C remains unchanged, D decreases by 1. All values are clamped to zero if negative. The rule applies regardless of the comparison, but the effect on A and D varies based on the comparison state, resolving contradictions in cross-feedback examples by aligning with observed behavior in both positive and counterexamples.

## TK02-004

When the action is V2, subtract 1 from tank A (index 0). If B < C (LOW), B and D increase by 1. If B = C (EQUAL), B and D remain unchanged. If B > C (HIGH), C remains unchanged. All tank levels are clamped to zero if they go below zero. The rule is validated by in_bucket examples where B > C results in no change to C, and counterexamples are resolved by ensuring B = C does not alter B/D. The rule is consistent with in_bucket examples and contradicts cross_feedback counterexamples where B = C leads to C/D changes, which are invalid under this rule.

## TK02-005

When V3 is opened and tank C's level is less than tank D's level (C < D), the delta applied to all tanks is [-1, 0, 0, 0]. The next state is calculated by adding this delta to each tank's level, ensuring no value is below zero.

## TK02-006

When V2 is opened and tank B's level is less than tank C's level (B < C), the next state is determined by applying a delta of [-1, 1, 0, 1] to all four tanks. This results in tank A decreasing by 1, tank B increasing by 1, tank C remaining unchanged, and tank D increasing by 1. All values are clamped to zero if negative.

## TK02-007

When V3 is opened and tank C's level is lower than tank D's level (C < D), tank C decreases by 1, while all other tanks remain unchanged. This is determined by comparing C and D before the valve action, with the delta vector [0, 0, -1, 0] applied exclusively to tank C in this case.

## TK02-008

When V2 is activated and the comparison between tanks B and C is HIGH (B > C), the delta is [-1, 0, 0, 0]. This causes tank A to decrease by 1 (clamped to 0) while tanks B, C, and D remain unchanged. The rule applies only to the HIGH condition, with no defined behavior for EQUAL or LOW comparisons.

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
