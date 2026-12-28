# L1 Skill Library

## TK10-001

When V1 is opened, the change vector depends on the comparison between tanks A and B. If A < B (LOW), the delta is [0, -1, 0, 1]. If A > B (HIGH), the delta is [0, +1, 0, +1]. If A = B (EQUAL), the delta is [0, +1, 0, 0]. All changes are applied simultaneously, with tanks clamped to zero if negative. This rule resolves in_bucket and cross_feedback evidence by allowing EQUAL cases to trigger a non-zero delta, aligning with observed counterexamples where A=B leads to B+1 and D unchanged. The original claim that EQUAL is excluded is invalid, as the revised rule consistently matches all provided examples.

## TK10-002

When V2 is opened, D increases by 1. If B equals C, then B decreases by 1; otherwise, no changes to B or C occur. A and C remain unchanged regardless of comparison. All changes apply simultaneously, with levels clamped to zero if negative. The rule holds for all cases, including cross-feedback examples where D increases even when B ≠ C, contradicting the original skill's 'no change' claim for B/C inequality. The correct condition is that D always increases by 1, with B's change dependent solely on B=C equality. The original skill's 'no change' rule for B≠C is invalid, as evidenced by counterexamples where D increases regardless of B/C relation.

## TK10-003

When action V3 is opened and tanks C and D are in a LOW comparison (C < D), the next state is computed by subtracting 1 from tank D, leaving all other tanks unchanged. This rule applies consistently across all observed transitions where C < D, with D decreasing by 1 and other tanks remaining the same.

## TK10-004

When V2 is opened, tank D increases by 1, while tanks A, B, and C remain unchanged. This occurs when tank B is lower than tank C (LOW comparison), as evidenced by all observed transitions where B < C and D increments by 1.

## TK10-005

When V3 is opened and tanks C and D are in HIGH (C > D) comparison, the delta is [0,1,-1,0], updating tanks A, B, C, D as [max(0, A+0), max(0, B+1), max(0, C-1), max(0, D+0)].

## TK10-006

When V1 is opened and the levels of tanks A and B are equal, tank B's level increases by 1, while tanks A, C, and D remain unchanged. This rule is derived from the consistent delta [0,1,0,0] observed across all examples where A equals B before the action.

## TK10-007

When V2 is opened and tank B is higher than tank C, tank A increases by 1, tank B decreases by 1, tank C remains unchanged, and tank D decreases by 1. All values are clamped to zero if negative.

## TK10-008

When V1 is opened and tank A is greater than tank B (HIGH), the levels change by [1, 0, -1, 1]. This rule applies exclusively to cases where A > B, as validated by in_bucket examples. For other comparison cases (LOW or EQUAL), no rule is defined, and next_state changes are not determined by this rule.

## TK10-009

When the action is V1 and the comparison between tanks A and B is HIGH (A > B), the next state is computed by adding [1, 0, 0, 1] to all four tanks, clamping negative values to zero. This rule applies exclusively to HIGH comparisons; other cases (LOW, EQUAL) are unaddressed and not governed by this rule.

## TK10-010

When action V3 is applied and the comparison between tanks C and D is EQUAL (i.e., C == D), the four tanks are updated by [1, 1, 0, -1]. This rule is derived from consistent delta patterns across examples where C and D are equal, ensuring simultaneous updates to all tanks based on the valve's fixed change vector for this condition.
