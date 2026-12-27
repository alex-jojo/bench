# L1 Skill Library

## TK12-001

When V1 is opened and tanks A and B are equal, decrease tank A by 1, leaving tanks B, C, and D unchanged. This rule applies specifically to the comparison case where A equals B, as observed in all provided examples.

## TK12-002

When V1 is opened and tank A is higher than tank B (A > B), tank A decreases by 1, tank B remains unchanged, tank C increases by 1, and tank D decreases by 1. All updated values are clamped to zero if negative.

## TK12-003

When V1 is opened and tank A is less than tank B (LOW), the deltas applied are [-1, 0, +1, 0]. This results in tank A decreasing by 1, tank B remaining unchanged, tank C increasing by 1, and tank D remaining the same, with all values clamped to zero if negative.

## TK12-004

When action V2 is applied and tank B's level is less than tank C's level (B < C), the water levels are updated by adding 0 to A, 0 to B, +1 to C, and -1 to D. This results in the next state by applying the delta vector [0, 0, 1, -1] to all tanks, clamped at zero if negative. The rule applies exclusively to B < C; other cases are untested and not defined by the skill.

## TK12-005

When V1 is activated and the comparison between tanks A and B is LOW (A < B), the next state is computed by adding [0, 0, 1, 0] to all four tanks, clamping at zero. This rule applies specifically to the observed case where A=0, B=7, C=8, D=3, resulting in C increasing by 1.

## TK12-006

When V2 is activated and the before state shows B and C levels are equal (EQUAL), the next state increases C by 1 (delta [0,0,1,0]), leaving other tanks unchanged. This rule applies specifically to the condition where B=C before the valve opens.

## TK12-007

When V3 is opened and tanks C and D are equal before the action, the next state increases tank C by 1 and leaves all other tanks unchanged. This is determined by observing that in all provided transitions, C and D are equal before the action, resulting in a consistent +1 to C and 0 to other tanks.

## TK12-008

When V3 is opened, the delta depends on the comparison between tanks C and D. If C > D (HIGH), apply [0,1,-1,0] (B increases by 1, C decreases by 1). If C = D (EQUAL), apply [0,0,1,0] (C increases by 1). If C < D (LOW), no delta is applied. This rule reconciles in_bucket examples and cross_feedback counterexamples by distinguishing between C > D and C = D, resolving discrepancies in the original rule's EQUAL case.

## TK12-009

When V2 is opened, the change vector depends on the comparison between tanks B and C. If B > C (HIGH), the levels change by +1 to A, -1 to B, 0 to C, and -1 to D. If B < C (LOW), the levels change by 0 to A, 0 to B, +1 to C, and -1 to D. If B == C (EQUAL), the levels change by 0 to A, 0 to B, 0 to C, and -1 to D. All values are capped at zero. This rule aligns with in_bucket examples and resolves cross_feedback contradictions by defining distinct updates for all comparison cases.

## TK12-010

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is calculated by adding [1,1,-1,0] to the before state, clamping all values to zero if negative. This rule applies consistently across all observed examples where C < D.
