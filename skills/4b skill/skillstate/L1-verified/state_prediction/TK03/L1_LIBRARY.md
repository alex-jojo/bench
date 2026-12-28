# L1 Skill Library

## TK03-001

When V2 is opened and tank B is lower than tank C (B < C), the water levels are updated by subtracting 1 from A and B, adding 1 to C, and leaving D unchanged. This applies universally for all before states where B < C, with no exceptions observed in the provided examples.

## TK03-002

When B equals C, opening V2 decreases A and C by 1 while leaving B and D unchanged. When B ≠ C, the valve's effect is undefined and must be determined by other rules not specified in the evidence. The rule applies exclusively to cases where B equals C, as evidenced by in_bucket examples and cross_feedback counterexamples where B ≠ C violate the condition.

## TK03-003

When V3 is opened and tanks C and D are equal, subtract 1 from tanks A and C, leaving B and D unchanged. If any resulting tank level is below zero, set it to zero.

## TK03-004

When V2 is opened, if tank B's level is less than tank C's level (B < C), the next state is computed by subtracting 1 from tank A, subtracting 1 from tank B, adding 1 to tank C, and leaving D unchanged. This applies specifically to the comparison case where B < C, with the delta vector [-1, -1, 1, 0]. The rule is conditionally applied only when B < C, and unaffected values remain unchanged otherwise. Other cases (B ≥ C) are not governed by this rule.

## TK03-005

When V3 is opened, the next state is computed by: if C < D, then A decreases by 1, B increases by 1, C increases by 1, and D remains unchanged. If C ≥ D, then A decreases by 1, B remains unchanged, C decreases by 1, and D remains unchanged. All values are clamped to zero if negative. The rule applies exclusively based on the comparison between C and D, not on their equality.

## TK03-006

When the action is V3, the next state is computed by decreasing the third tank (C) by 1, while all other tanks remain unchanged. This applies regardless of the comparison case between tanks C and D, as the delta is consistently [0, 0, -1, 0] across all observed transitions.

## TK03-007

When action V2 is opened, if tank B's level is strictly greater than tank C's level (B > C), tank D's level increases by 1. If B ≤ C, tank A decreases by 1, tank B decreases by 1, and tank C increases by 1. This rule applies only to cases where B > C, and all other scenarios are unaddressed by this rule.

## TK03-008

When V1 is opened and tank A is less than tank B (A < B), the level deltas are [0, 1, 0, -1]. This means tank B increases by 1, tank D decreases by 1, while tanks A and C remain unchanged. The rule applies only when A < B, and all updates are applied simultaneously with zero clamping.

## TK03-009

When the action is V3 and the comparison between tanks C and D is LOW (C < D), the next state is computed by adding [0,1,1,0] to each tank's level, clamping negative values to zero.

## TK03-010

When the action is V1 and tanks A and B are equal, the next state is calculated by adding 1 to tank A, subtracting 1 from tank B and C, and leaving tank D unchanged. All values are clamped to zero if negative.

## TK03-011

When V1 is opened and tank A's level is higher than tank B's (HIGH), tank A increases by 1 while tanks B, C, and D remain unchanged. This rule applies to all before states where A > B, as observed in the transitions.
