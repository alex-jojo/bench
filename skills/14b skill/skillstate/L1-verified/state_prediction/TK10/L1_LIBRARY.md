# L1 Skill Library

## TK10-001

When action is V1 and the comparison between A and B is LOW (A < B), the next state is calculated by decreasing B by 1 and increasing D by 1, with A and C unchanged. This is evident from the observed transitions where all before states have A < B and the resulting level deltas consistently show [0,-1,0,1].

## TK10-002

When action is V2 and B equals C (B == C), the valve decreases B by 1 and increases D by 1, leaving A and C unchanged. This rule applies to all observed transitions where V2 is opened under the condition that B and C are equal, resulting in the level_delta [0,-1,0,1]. The counterexample in cross_feedback fails because B != C, violating the rule's precondition. Uncertain cases occur when B != C, as the rule's scope does not apply, leaving other mechanisms unobserved.

## TK10-003

When V3 is opened and the level of tank C (before[2]) is less than tank D (before[3]), the fourth tank (D) decreases by 1, while tanks A, B, and C remain unchanged. This is observed in all examples where the before state satisfies C < D, resulting in a level delta of [0,0,0,-1].

## TK10-004

When action V2 is applied, if the level of tank B is LOW or EQUAL compared to tank C (B ≤ C), then tank D increases by 1 while all other tanks remain unchanged. This condition accounts for both observed cases where B < C (positive examples) and B = C (counterexamples), as D increased in both scenarios. The original rule (B < C) was contradicted by counterexamples where B = C but D still increased, necessitating the revised condition B ≤ C to align with all evidence.

## TK10-005

When the action is V3 and the before state has tank C higher than tank D (C > D), opening V3 increases tank B by 1, decreases tank C by 1, and leaves tanks A and D unchanged. This rule applies to all observed transitions where the comparison between C and D is HIGH, resulting in the level_delta [0,1,-1,0]. Counterexamples arise when C ≤ D, as the rule does not specify behavior for these cases, leaving outcomes untestable. The condition C > D strictly separates valid applications of the rule from scenarios where the rule’s effects are undefined.

## TK10-006

When action V1 is applied, if the levels of tanks A and B are equal (comparison case EQUAL), then tank B increases by 1 while all other tanks remain unchanged. This is evident from the observed transitions where all before states had A and B equal, and the effect consistently added 1 to B without altering A, C, or D.

## TK10-007

When V2 is opened and tank B's level is higher than tank C's (B > C), the next state is computed by increasing tank A by 1, decreasing tank B by 1, leaving tank C unchanged, and decreasing tank D by 1. All levels are clamped to zero if negative. This applies to all observed cases where B > C, with the exact delta [1,-1,0,-1].

## TK10-008

When action V1 is applied and tank A's level is greater than tank B's (A > B), the next state is computed by adding [1, 0, -1, 1] to the before state, clamping any negative values to zero. This rule applies consistently across all observed transitions where A > B, resulting in the specified level deltas. Counterexamples arise when A ≤ B, as the rule does not define behavior for these cases, leaving them unobserved and uncertain.

## TK10-009

When action V1 is applied and the before state has A > B (HIGH comparison), the next state is computed by adding 1 to tanks A and D, and subtracting 1 from tank C (if possible), leaving B unchanged. This is supported by positive examples where B remains stable and C decreases by 1 or stays at 0. Counterexamples show B decreasing and C unchanged, contradicting the rule’s claim that B and C are unaffected. The revised rule retains the original A+1, D+1, C-1 pattern for valid cases, while acknowledging discrepancies in B’s behavior as unobserved or inconsistent with the stated rule.

## TK10-010

When action is V3 and tanks C and D are equal (before[2] == before[3]), apply the delta [1,1,0,-1] to all four tanks simultaneously, clamping negative values to zero. This rule is supported by all observed examples where C and D were equal before opening V3, resulting in A and B increasing by 1, C unchanged, and D decreasing by 1.
