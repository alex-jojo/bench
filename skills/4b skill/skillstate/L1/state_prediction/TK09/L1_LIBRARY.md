# L1 Skill Library

## TK09-001

When tanks C and D are equal, opening V3 applies a fixed delta of [-1, -1, +1, 0] to all tanks, clamping negative values to zero.

## TK09-002

When V3 is opened and tank C is less than tank D (C < D), tank A decreases by 1, tank B remains unchanged, tank C remains the same, and tank D increases by 1. All values are clamped to zero if negative.

## TK09-003

When V2 is opened and tanks B and C are equal, tank A decreases by 1, tank C increases by 1, while tanks B and D remain unchanged. This rule applies specifically when B equals C before the action, with all other tanks unaffected.

## TK09-004

When V1 is opened and tank A's level is less than tank B's level (A < B), the next state is calculated by subtracting 1 from tank B and tank C, while tanks A and D remain unchanged. The resulting levels are max(0, A + 0), max(0, B - 1), max(0, C - 1), and max(0, D + 0).

## TK09-005

When V1 is opened and tank A is higher than tank B (A > B), tank B decreases by 1, tank C increases by 1, and tank D increases by 1. Tank A remains unchanged. All values are clamped to zero or higher.

## TK09-006

When V1 is opened and the comparison between tanks A and B is EQUAL, the delta is [0, 0, -1, 0]. This rule applies to all transitions where A and B are equal, resulting in tank C decreasing by 1 while others remain unchanged.

## TK09-007

When V2 is opened, the fourth tank (D) increases by 1 regardless of the comparison between tanks B and C. The change vector is [0, 0, 0, 1], as all observed transitions show D incrementing by 1 while B and C remain unchanged.

## TK09-008

When V3 is opened and tank C is higher than tank D (C > D), tank C increases by 1, while tanks A, B, and D remain unchanged.

## TK09-009

When V1 is activated and tanks A and B are in a HIGH comparison (A > B), the next state increases tanks C and D by 1 each, leaving A and B unchanged. This rule applies specifically to the before state where A > B, with delta [0,0,1,1].

## TK09-010

When V2 is opened and tank B is higher than tank C, tank B increases by 1, tank C decreases by 1, and tank D increases by 1. All values are clamped to zero if negative.

## TK09-011

When V2 is opened and the level of B is higher than C (B > C), both B and C increase by 1, while A and D remain unchanged.
