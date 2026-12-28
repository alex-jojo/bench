# L1 Skill Library

## TK01-001

When V3 is opened and tank C's level is less than tank D's level (C < D), subtract 1 from tank A, leave tank B unchanged, subtract 1 from tank C, and add 1 to tank D. All values are clamped to zero if negative.

## TK01-002

When the action is V1, apply delta [-1, 1, -1, 0] if A < B (LOW), [0, 1, 0, 0] if A = B (EQUAL), and [1, 0, 1, 0] if A > B (HIGH). This rule aligns with in_bucket examples (LOW triggers delta [-1,1,-1,0]) and resolves cross_feedback contradictions by applying distinct deltas for EQUAL and HIGH cases, where previous rules failed. The rule is consistent with all observed evidence, including cross_feedback cases where EQUAL or HIGH comparisons triggered deltas. Other conditions remain unverified.

## TK01-003

When V2 is opened and tank B is lower than tank C (B < C), the next state is computed by subtracting 1 from B, adding 1 to C, and subtracting 1 from D, with all values clamped to zero if negative.

## TK01-004

Valve V3 increases tank D by 1 only when tanks C and D are equal (C=D). For all other cases (C≠D), the valve's effect is undefined and not constrained by the skill's description. The rule is validated by in_bucket examples where C=D and D increases by 1, and remains untested when C≠D. Cross-feedback counterexamples violate this condition by altering D when C≠D, which is outside the skill's scope.

## TK01-005

When tanks B and C are equal before opening V2, the valve increases tank C by 1. Other tanks remain unchanged. This rule is validated by 10 consistent examples where B=C, but contradicted by cross-feedback cases where B≠C and next_state shows changes to B and C, violating the rule's scope.

## TK01-006

When A and B are equal, opening V1 increases B by 1, leaving other tanks unchanged. The rule applies only if before[A] == before[B], with delta [0,1,0,0] applied to all four tanks, clamped to zero if negative.

## TK01-007

When the action is V2 and the before state shows B > C (HIGH), the next state is computed by adding 1 to B and 1 to D, while A and C remain unchanged. All values are clamped to zero if negative.

## TK01-008

When action V1 is applied and the level of tank A is higher than tank B (A > B), the resulting state is calculated by increasing A by 1, leaving B unchanged, increasing C by 1, and leaving D unchanged. All values are clamped to zero if negative. This rule applies exclusively to the HIGH comparison case (A > B); other cases (LOW or EQUAL) are not governed by this rule and may exhibit unobserved behavior.

## TK01-009

When valve V3 is activated, the delta [1, 0, 1, 0] applies exclusively when tank C is strictly greater than tank D (C > D). This rule is validated in 17 in_bucket cases where C > D, producing consistent next_state outcomes. Cross_feedback counterexamples (9 instances) involve C ≤ D, where the delta [1, 0, 1, 0] is not triggered, and observed deltas (e.g., [-1, 0, -1, 1]) contradict the rule’s scope. The rule’s validity is preserved because it only governs transitions where C > D, and other cases are not governed by this rule. The delta [1, 0, 1, 0] is applied only when C > D, with all changes occurring simultaneously and clamped to zero if negative. Other cases (C ≤ D) remain unaddressed by this rule, leaving their outcomes open to alternative explanations.
