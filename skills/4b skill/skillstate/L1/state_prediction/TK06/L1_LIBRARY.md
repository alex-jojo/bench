# L1 Skill Library

## TK06-001

When V1 is opened, tank A decreases by 1, while tanks B, C, and D remain unchanged. This applies regardless of the comparison between tanks A and B before the action, as all observed transitions show a consistent delta of [-1, 0, 0, 0].

## TK06-002

When V1 is opened and tanks A and B are equal, the next state is computed by subtracting 1 from tanks B and C, leaving A and D unchanged. The rule applies only when A equals B before the action.

## TK06-003

When V2 is opened and tank B's level is higher than tank C's level, tank C increases by 1 and tank D decreases by 1, with all levels clamped to zero if negative.

## TK06-004

When action is V2 and before[B] > before[C], next_state is before with C increased by 1 (delta [0,0,1,0]).

## TK06-005

When V3 is opened and tank C is higher than tank D (HIGH), tank B increases by 1, tank C decreases by 1, and tank D increases by 1, while tank A remains unchanged. This rule applies when the comparison between C and D is HIGH, as evidenced by the consistent delta [0,1,-1,1] across all transitions.

## TK06-006

When V3 is opened and the comparison between tanks C and D is LOW (C < D), the next state is computed by adding [0, 1, 0, -1] to the before state, clamping all values to zero if negative.

## TK06-007

When the action is V2 and the level of tank B is less than the level of tank C (B < C), the next state is calculated by adding the delta vector [1, 0, -1, -1] to the before state, with each tank's level clamped to zero if negative.

## TK06-008

When V1 is opened and tank A's level is higher than tank B's level (A > B), the deltas for tanks A, B, C, D are +1, 0, -1, +1 respectively. All updated levels are clamped to zero if negative.

## TK06-009

When the action is V2, the next state is computed by adding [1, 0, 0, 0] to the before state, regardless of the comparison between tanks B and C. This rule is derived from the consistent level_delta observed across all transitions, where only tank A increases by 1, while tanks B, C, and D remain unchanged. The comparison_case between B and C does not influence the delta, as all transitions show identical updates.

## TK06-010

When V3 is opened and tanks C and D are equal, the next state is the before state plus a delta of [1,0,0,0], with each tank's level clamped at zero.
