# L1 Skill Library

## TK01-001

When action V3 is applied, if tank C (before[2]) is less than tank D (before[3]), the next state is computed by subtracting 1 from tanks A and C, leaving B unchanged, and adding 1 to D. This rule applies consistently across all observed examples where C < D, with the delta [-1,0,-1,1] applied to [A,B,C,D] respectively, clamping negative values to zero. Counterexamples show the rule is incorrectly applied when C is not less than D, violating the condition. Cases where C ≥ D remain uncertain as no rule is defined for those scenarios.

## TK01-002

When action is V1 and A is less than B (LOW), subtract 1 from A and C, add 1 to B, and leave D unchanged. This results in the next state where A decreases by 1, B increases by 1, C decreases by 1, and D remains the same. All observed transitions confirm this rule applies when A < B, with no variation in the delta pattern across examples.

## TK01-003

When the action is V2 and the before state has B < C (LOW), the next state is computed by applying the delta [0,-1,1,-1] to all four tanks, clamping negative values to zero. This rule consistently explains all observed transitions where V2 reduces B by 1, increases C by 1, and decreases D by 1, with A unchanged, under the condition that B is initially less than C.

## TK01-004

When action V3 is applied, if tanks C and D are equal, then tank D increases by 1 while all other tanks remain unchanged. This condition is consistently met in all observed examples where C=D, leading to the specific level_delta [0,0,0,1]. Counterexamples where C≠D do not contradict this rule, as the condition explicitly requires equality for the effect to occur. The rule holds for all cases where the condition is satisfied, but no claims are made about scenarios where C≠D.

## TK01-005

When V2 is opened and the levels of B and C are equal, the next state increases C by 1 while leaving A, B, and D unchanged. This is determined by checking if before[1] == before[2] (B equals C) and applying the delta [0,0,1,0] to all four tanks, clamping any negative values to zero.

## TK01-006

When action V1 is performed, if tanks A and B are EQUAL, tank B increases by 1 while others remain unchanged. This is supported by 8 consistent cases where A=B before V1, leading to B+1 and no other changes. The counterexample [8,6,11,9]→[9,6,12,9] fails because A≠B, violating the EQUAL condition, and the rule does not govern this scenario. The rule applies only when A=B, leaving other cases unobserved. The exact update is [0,1,0,0] for EQUAL, with no defined behavior when A≠B.

## TK01-007

When V2 is opened and tank B's level is higher than tank C's (HIGH), the action increases B and D by 1, leaving A and C unchanged. This is confirmed by 16 consistent examples where B > C results in deltas [0,1,0,1]. Counterexamples arise when B ≤ C, as the rule does not specify behavior for these cases. The exact update is [0,1,0,1] for HIGH comparison cases, with other scenarios remaining unobserved.

## TK01-008

When action V1 is applied and the before state has tank A level greater than tank B (A > B), the next state increases A and C by 1 while keeping B and D unchanged. This is confirmed by all observed transitions where A > B consistently results in level deltas [1,0,1,0], with no other properties varying across examples.

## TK01-009

When V3 is opened and the level of tank C is greater than tank D (C > D), the next state is computed by increasing tank A and C by 1, while tanks B and D remain unchanged. This rule applies because all observed transitions with V3 show C > D, and the consistent delta [1,0,1,0] matches the effect of adding 1 to A and C. The condition is testable by checking if before[2] > before[3] in the before state, and the next state is derived by applying the delta vector [1,0,1,0] to each tank, clamping negative values to zero.
