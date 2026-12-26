# L1 Skill Library

## TK06-001

When action is V1 and the comparison between tanks A and B is LOW (A < B), the next state is computed by decreasing A by 1, leaving B, C, and D unchanged, with A clamped at zero if necessary.

## TK06-002

When action V1 is applied and tanks A and B are equal, subtract 1 from B and C, leaving A and D unchanged, provided that the resulting levels do not drop below zero. This rule applies to the observed transitions where the before state satisfies A = B, and the effect consistently reduces B and C by 1 while maintaining A and D.

## TK06-003

When the action is V2 and tank B's level exceeds tank C's level (B > C), opening V2 increases tank C by 1 and decreases tank D by 1, while tanks A and B remain unchanged. This rule applies only when B > C, as evidenced by consistent outcomes in 29 cases where this condition holds. Counterexamples occur when B ≤ C, as the rule does not specify behavior in these scenarios. The exact update is [0, 0, 1, -1], applied only when B > C, with all other cases left unobserved.

## TK06-004

When action V2 is applied, if tank B's level is greater than tank C's level (B > C), the next state is computed by adding [0, 0, 1, -1] to the before state, clamping any negative values to zero. This increases tank C by 1 and decreases tank D by 1, while leaving tanks A and B unchanged. The original rule incorrectly stated D remains unchanged, but counterexamples show D consistently decreases by 1 when B > C, confirming the corrected delta vector.

## TK06-005

When action V3 is applied and tank C is higher than tank D (comparison case HIGH), the next state is computed by increasing B by 1, decreasing C by 1, and increasing D by 1, with A unchanged. This rule applies to all observed transitions where C > D, producing the level delta [0,1,-1,1].

## TK06-006

When action is V3 and tank C is less than tank D (LOW), the next state increases tank B by 1 and decreases tank D by 1, leaving tanks A and C unchanged. This is observed in all provided examples where C < D, resulting in level deltas [0,1,0,-1]. Other cases (EQUAL or HIGH) are not covered here and remain open.

## TK06-007

When V2 is opened and tank B is LOW compared to tank C (B < C), the action increases tank A by 1, leaves tank B unchanged, decreases tank C by 1, and decreases tank D by 1. All changes occur simultaneously, with levels clamped at zero if negative. This rule applies consistently across the observed examples where B < C, producing the exact level_delta [1,0,-1,-1].

## TK06-008

When action V1 is applied and tank A's level is higher than tank B's (A > B), the next state is computed by adding 1 to A, 0 to B, subtracting 1 from C, and adding 1 to D. If any resulting level is negative, it is set to zero.

## TK06-009

When V2 is opened and B equals C, tank A increases by 1 while B, C, and D remain unchanged. This rule applies only when B == C before the action, as all positive examples satisfy this condition and show the delta [1,0,0,0]. Counterexamples involve cases where B != C, leading to unverified or conflicting next_states, confirming the rule's strict dependency on B == C. Other scenarios are left unobserved as no alternative rule is defined for V2 when B != C.

## TK06-010

When action V3 is applied, if tanks C and D are equal (EQUAL), then tank A increases by 1 while tanks B, C, and D remain unchanged. This rule applies consistently across all observed transitions where C and D are equal, resulting in a level delta of [1,0,0,0].
