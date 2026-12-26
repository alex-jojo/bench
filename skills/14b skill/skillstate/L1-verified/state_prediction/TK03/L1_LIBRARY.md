# L1 Skill Library

## TK03-001

When action V2 is performed, if tank B (the left side of V2) is LOW compared to tank C (the right side), the next state is computed by decreasing B by 1, increasing C by 1, and leaving A and D unchanged. This applies to all observed cases where B < C before opening V2.

## TK03-002

When action is V2 and tanks B and C are equal, the next state is computed by decreasing tank A by 1, decreasing tank C by 1, and leaving tanks B and D unchanged. This rule applies consistently across all observed examples where B equals C, resulting in a level delta of [-1, 0, -1, 0].

## TK03-003

When action V3 is applied and tanks C and D are equal in the before state, the next state is computed by subtracting 1 from tanks A and C, leaving B and D unchanged, with any negative values clamped to zero. This is evidenced by all observed transitions where C and D were equal before V3 activation, resulting in level deltas [-1, 0, -1, 0] across the four tanks.

## TK03-004

When V2 is opened and B < C (LOW case), the next state is computed by decreasing A by 1, increasing C by 1, and leaving B and D unchanged. This rule applies strictly when B < C. Counterexamples show that B decreases (delta -1) instead of remaining unchanged (delta 0) in cases where B < C, violating the rule. These inconsistencies suggest the rule may not fully capture the actual behavior, but the condition B < C remains the defining factor for the rule's applicability. Cases where B ≥ C are not covered by this rule and remain unobserved. The exact update is delta [-1, 0, 1, 0] for the before state satisfying B < C.

## TK03-005

When the action is V3 and the comparison between tanks C and D in the before state is LOW (C < D), the next state is computed by applying the delta [-1, 1, 1, 0] to all four tanks, clamping any negative values to zero. This condition consistently produces the observed level deltas across all provided examples.

## TK03-006

When action is V3, if tank C's level is greater than or equal to tank D's level (C >= D), then opening V3 decreases tank C by 1, leaving other tanks unchanged. This condition is supported by all observed examples where C >= D, resulting in the level delta [0,0,-1,0]. Counterexamples show other tanks (A, B) changing when V3 is opened, which violates the valve's assignment to only affect C and D. These discrepancies suggest the rule may be incomplete or the counterexamples contain errors, as the valve's effect should strictly limit changes to its assigned tanks.

## TK03-007

When action V2 is performed, if tank B (before[1]) is greater than tank C (before[2]), the next state is [A, B, C, D+1], as observed in all transitions where this condition holds and tank D increases by exactly 1 while others remain unchanged.

## TK03-008

When action is V1 and the comparison between A and B is LOW (A < B), the next state is computed by adding [0,1,0,-1] to each tank's level, clamping to zero if necessary. This rule applies to all observed examples where A is less than B, resulting in B increasing by 1 and D decreasing by 1, while A and C remain unchanged.

## TK03-009

When action is V3 and the comparison between C and D is LOW (C < D), the next state is computed by adding [0,1,1,0] to the before state, clamping any negative values to zero. This rule applies to the observed effect where opening V3 increased B and C by 1 each while leaving A and D unchanged, as seen in the transition from [0,10,1,2] to [0,11,2,2]. However, counterexamples exist where C < D but the next state shows A decreasing, suggesting the rule may not universally apply. The discrepancy indicates that additional conditions or exceptions might influence the outcome, though the core rule remains valid for cases where it holds.

## TK03-010

When action is V1 and tanks A and B are equal, the next state is computed by increasing A by 1, decreasing B by 1, decreasing C by 1, and leaving D unchanged, with any negative values clamped to zero. This applies to all observed examples where A equals B, resulting in the level delta [1,-1,-1,0].

## TK03-011

When action is V1 and tanks A > B (HIGH), tank A increases by 1 while B, C, D remain unchanged. This is supported by 25 consistent examples where A > B and the update matches. Counterexamples like [0,9,7,10] (A < B) or [3,3,8,2] (A = B) fall outside the condition's scope, as the rule explicitly applies only when A > B. Uncertain cases involving A ≤ B lack defined behavior in the rule, leaving their outcomes unobserved.
