# L1 Skill Library

## TK03-001

When the action is V2 and the before state has B < C (i.e., before[1] < before[2]), the next state is calculated by subtracting 1 from A, subtracting 1 from B, adding 1 to C, and leaving D unchanged. All values are clamped to zero if negative.

## TK03-002

When the action is V2 and the level of tank B equals the level of tank C, the next state is computed by decreasing tank A by 1, tank B remains unchanged, tank C decreases by 1, and tank D remains unchanged.

## TK03-003

When the action is V3 and the before state has tanks C and D equal (before[2] == before[3]), the next state is [before[0]-1, before[1], before[2]-1, before[3]]. This rule applies exclusively to this condition, as all observed transitions meeting C=D result in A and C decreasing by 1 while B and D remain unchanged. Cases where C≠D are not governed by this rule, and their outcomes remain unspecified.

## TK03-004

When the action is V2, the next state is calculated by decreasing tank A by 1, decreasing tank B by 1, increasing tank C by 1, and leaving tank D unchanged. This applies regardless of the relationship between B and C. If any resulting level is below zero, it is set to zero. The rule does not depend on comparisons between tank levels. The original claim about B remaining unchanged was incorrect based on counterexamples. All changes occur simultaneously. The in_bucket example aligns with this rule because B=0, so B-1 becomes 0. The cross_feedback examples show consistent application of this delta vector, contradicting the original rule's conditions. The rule is fully determined by the action and the fixed delta vector, with no dependency on tank level comparisons. The skill's original description was incorrect, and the correct rule is universally applied for V2. The rule is consistent across all tested cases, including the in_bucket example. The change vector is [-1, -1, +1, 0].

## TK03-005

When the action is V3 and the comparison between tanks C and D (before state) is LOW (C < D), the next state is computed by subtracting 1 from tank A, adding 1 to tank B, adding 1 to tank C, and leaving tank D unchanged. This rule applies exclusively to the specified condition and action, with no effect on other comparisons or valves. Other cases remain unobserved and unspecified.

## TK03-006

When the action is V3, the next_state is calculated by decreasing the third tank's level by 1 while leaving the others unchanged, regardless of the comparison between tanks C and D. This applies when the before state has tanks C and D with any relationship, and the delta is [0, 0, -1, 0].

## TK03-007

When the action is V2, the next_state depends on the comparison between tanks B and C. If B < C (LOW), the delta is [-1, -1, +1, 0], decreasing A and B by 1, increasing C by 1, and leaving D unchanged. If B ≥ C (HIGH or EQUAL), the delta is [0, 0, 0, +1], increasing D by 1 while keeping others unchanged. This rule aligns with in_bucket examples and resolves contradictions in cross_feedback by correcting the original rule's incomplete delta for LOW cases. Uncertainty remains for cases where B = C but other tanks change, though such instances are rare in the provided data.

## TK03-008

When the action is V1 and the comparison case between tanks A and B is LOW (A < B), the next state is calculated by adding 1 to B and subtracting 1 from D, while A and C remain unchanged. This rule applies exclusively to the specified condition and assumes no other changes to the system.

## TK03-009

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is calculated by subtracting 1 from tank A, adding 1 to tanks B and C, and leaving tank D unchanged. This rule is consistent with the in_bucket example but contradicted by multiple cross_feedback cases where the rule's effect on A was inconsistent. The rule applies only to LOW comparisons and assumes A's value is at least 1 to avoid clamping to 0. Uncertainty remains for cases where A is 0 or the comparison is not LOW.

## TK03-010

When the action is V1 and tanks A and B are equal, the next state is computed by adding [1, -1, -1, 0] to the before state, clamping each value to zero. Other cases are left open.

## TK03-011

When the action is V1 and the before state has A > B, the next state is [A+1, B, C, D].
