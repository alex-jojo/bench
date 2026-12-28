# L1 Skill Library

## TK04-001

When action V1 is applied and the comparison between tanks A and B is EQUAL (i.e., before[A] == before[B]), the next state is computed by subtracting 1 from tank A, leaving tank B unchanged, adding 1 to tank C, and leaving tank D unchanged. This rule applies specifically to the EQUAL comparison case between A and B.

## TK04-002

When the action is V3 and the comparison between tanks C and D is HIGH (C > D), the next state is calculated by applying a delta of [0, -1, 0, 1] to all four tanks. This results in tank B decreasing by 1 and tank D increasing by 1, while tanks A and C remain unchanged. The rule applies specifically to cases where C > D, and the delta is determined by this comparison.

## TK04-003

When V2 is opened and tank B is lower than tank C (comparison_case is LOW), tank D increases by 1. The other tanks remain unchanged. This is determined by the consistent delta [0,0,0,1] across all observed transitions where B < C.

## TK04-004

When action V3 is applied, the delta depends on the comparison between tanks C and D. If C < D (LOW), the delta is [1, 0, 1, -1] (increase A and C by 1, decrease D by 1). If C = D (EQUAL), the delta is [0, 0, 0, 1] (increase D by 1). If C > D (HIGH), the delta is [0, -1, 0, 1] (decrease B by 1, increase D by 1). This rule aligns with in_bucket examples and resolves cross_feedback counterexamples by correctly applying delta based on the comparison case, not just equality of C and D.

## TK04-005

When action V1 is applied and tank A's level is less than tank B's level (A < B), the next state increases tank B by 1 while leaving all other tanks unchanged. This is determined by comparing A and B before the action, with the delta [0,1,0,0] applied to all four tanks, clamped to zero if negative.

## TK04-006

When V2 is opened, the delta is determined by the comparison of tanks B and C. If B equals C, the delta is [0,1,1,0]. If B < C, the delta is [0,0,0,1] (only D increases by 1). If B > C, the delta is [1,-1,1,0] (A increases by 1, B decreases by 1, C increases by 1, D remains the same). This rule aligns with in_bucket examples (B=C) and resolves cross_feedback contradictions by specifying distinct deltas for B < C and B > C. The original rule for B≠C was inconsistent with observed behavior, necessitating a revised condition.

## TK04-007

When V2 is opened, if tank B's level is greater than tank C's level (B > C), increment tank A by 1, decrement tank B by 1, increment tank C by 1, and leave tank D unchanged. If B ≤ C, leave A, B, and C unchanged and increment tank D by 1. All values are clamped to zero if negative. This rule aligns with in_bucket examples and resolves cross_feedback contradictions by explicitly defining D's behavior for B ≤ C cases, which were previously unaddressed in the original rule.

## TK04-008

When V1 is opened and the before state has A > B (HIGH), the next state is computed by adding 1 to A, 0 to B, subtracting 1 from C, and adding 1 to D. All values are clamped to zero if negative.

## TK04-009

When V3 is opened, the levels are updated by adding 1 to tank A, 1 to tank C, and subtracting 1 from tank D if tank C is strictly less than tank D. Otherwise, tank B is decreased by 1 and tank D is increased by 1. All levels are clamped to zero if negative.
