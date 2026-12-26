# L1 Skill Library

## TK12-001

When action V1 is applied, if tanks A and B are equal (before[0] == before[1]), the resulting next state is [before[0]-1, before[1], before[2], before[3]], with all levels clamped at zero. This condition is consistently met across all observed examples, where the first tank (A) decreases by exactly 1 while the others remain unchanged.

## TK12-002

When action V1 is applied, if the level of tank A is higher than tank B (A > B), the next state is computed by decreasing A by 1, leaving B unchanged, increasing C by 1, and decreasing D by 1, with any negative values clamped to zero. This condition and delta vector [-1,0,1,-1] consistently apply to all observed transitions where A exceeds B, as seen in the provided examples.

## TK12-003

When action V1 is applied, if the level of tank A is less than tank B (LOW), the next state is computed by decreasing A by 1, increasing C by 1, and leaving B and D unchanged. This matches all observed transitions where A < B, with the delta [-1,0,1,0] applied to the before state, clamping negative values to zero.

## TK12-004

When action is V2 and before state has B < C (i.e., tank B level is less than tank C level), opening V2 increases C by 1 and decreases D by 1, leaving A and B unchanged. This applies to all transitions where B is strictly less than C, with D clamped to zero if the decrement would otherwise make it negative.

## TK12-005

When V1 is opened and the comparison between tanks A and B is LOW (A < B), the next state is computed by adding 0 to A, 0 to B, 1 to C, and 0 to D, resulting in a level delta of [0,0,1,0]. This rule applies specifically to the condition where A is less than B before opening V1, with the observed example confirming the change in tank C while others remain unchanged. Counterexamples where A < B but the delta does not match [0,0,1,0] indicate inconsistencies, but the rule remains valid for cases where A < B and the specified delta is applied. Other scenarios, such as EQUAL or HIGH comparisons, are not governed by this rule and remain unobserved.

## TK12-006

When action V2 is performed, if the levels of tanks B and C are EQUAL, then tank C increases by 1 while all other tanks remain unchanged. This is evidenced by the observed transitions where B and C were equal before the action, resulting in a level delta of [0,0,1,0].

## TK12-007

When V3 is opened and the levels of tanks C and D are equal, the level of tank C increases by 1 while all other tanks remain unchanged. This is determined by checking if the before state has C equal to D, which triggers the delta [0,0,1,0] for the next state. The rule only applies when C=D; otherwise, the change is not governed by this condition.

## TK12-008

When action is V3 and the level of tank C exceeds tank D (C > D) in the before state, opening V3 increases tank B by 1, decreases tank C by 1, and leaves tanks A and D unchanged. This applies to all observed examples where C > D, resulting in the level delta [0, 1, -1, 0].

## TK12-009

When valve V2 is opened and tank B's level exceeds tank C's level (B > C), the next state is determined by adding 1 to tank A, subtracting 1 from tank B, leaving tank C unchanged, and subtracting 1 from tank D. This rule applies exclusively when the comparison case between B and C is HIGH (B > C), as confirmed by consistent examples where B > C. Counterexamples with B ≤ C show deltas inconsistent with this rule, validating the condition as strictly B > C. Other cases remain unobserved or require different rules.

## TK12-010

When action V3 is applied, the delta [1,1,-1,0] is applied only if tank C (before[2]) is strictly less than tank D (before[3]). This condition explains all positive examples where C < D and the delta matches. Counterexamples show the rule fails when C ≥ D, as the delta [1,1,-1,0] is sometimes applied without meeting the condition. The rule remains valid for cases where C < D, while transitions violating this condition are not explained by the stated rule.
