# L1 Skill Library

## TK09-001

When tanks C and D are equal, opening V3 applies a fixed delta of [-1, -1, +1, 0] to all tanks, clamping negative values to zero.

## TK09-002

When V3 is opened and tank C is less than tank D (C < D), tank A decreases by 1, tank B remains unchanged, tank C remains the same, and tank D increases by 1. All values are clamped to zero if negative.

## TK09-003

When V2 is opened and tanks B and C are equal, tank A decreases by 1, tank C increases by 1, while tanks B and D remain unchanged. This rule applies specifically when B equals C before the action, with all other tanks unaffected.

## TK09-004

When V1 is opened, the next state is determined by comparing A and B. If A < B, subtract 1 from B and C, with A and D unchanged. If A ≥ B, subtract 1 from B and add 1 to C, with D increasing by 1. This rule aligns with in_bucket examples (D remains unchanged when A < B) and resolves cross_feedback contradictions by explicitly modifying D when A ≥ B, while maintaining the original B/C logic. D's behavior is now conditionally tied to the A/B comparison, ensuring consistency across all cases.

## TK09-005

When V1 is opened and tank A is higher than tank B (A > B), tank B decreases by 1, tank C increases by 1, and tank D increases by 1. Tank A remains unchanged. All values are clamped to zero or higher.

## TK09-006

When V1 is opened and the comparison between tanks A and B is EQUAL, the delta is [0, 0, -1, 0]. This rule applies to all transitions where A and B are equal, resulting in tank C decreasing by 1 while others remain unchanged.

## TK09-007

When V2 is opened, the fourth tank (D) increases by 1 regardless of the comparison between tanks B and C. The change vector is [0, 0, 0, 1], as all observed transitions show D incrementing by 1 while B and C remain unchanged.

## TK09-008

When V3 is opened and tank C is higher than tank D (C > D), tank C increases by 1, while tanks A, B, and D remain unchanged.

## TK09-009

When V1 is activated, the delta is determined by the comparison of A and B before activation. If A > B (HIGH), delta is [0,0,1,1]. If A < B (LOW), delta is [0,-1,-1,0]. If A = B (EQUAL), delta is [0,0,0,0]. This rule applies exclusively to the before state, with no changes to unaffected values. The delta vector is determined solely by the comparison of A and B before activation, and unaffected values remain unchanged.

## TK09-010

When V2 is opened, tank D increases by 1. If tank B is higher than tank C (HIGH), tank B increases by 1 and tank C decreases by 1. All values are clamped to zero if negative. The rule applies exclusively to the HIGH case for B and C; other comparisons (EQUAL or LOW) result in no changes to B and C, but D always increases by 1 regardless of comparison. This rule reconciles in_bucket examples with cross_feedback counterexamples by ensuring D increases consistently while B/C adjust only for HIGH cases.

## TK09-011

When V2 is opened, D increases by 1. If B > C, then B and C increase by 1; otherwise, B and C remain unchanged. A remains unchanged, and D increases by 1 regardless of B and C's relationship. This rule aligns with in_bucket examples and resolves counterexamples by ensuring D always increases when V2 is opened, while B and C only change when B > C. Other cases remain unobserved and open to further validation.
