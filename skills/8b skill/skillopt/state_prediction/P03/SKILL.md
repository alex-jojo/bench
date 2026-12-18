

## Click Toggle Rule
When a button is clicked, its value is flipped (0 becomes 1, 1 becomes 0). This applies to all glyphs, but neighbor effects depend on glyph-specific rules not fully observable in the provided cases.

## Glyph Transition Rules

- **g1**:
  - Clicked as 0: Toggle to 1. Neighbors with value 1 become 0; neighbors with value 0 remain 0.
  - Clicked as 1: Toggle to 0. Neighbors with value 0 become 0; neighbors with value 1 remain 1.

- **g2**:
  - Clicked as 0: Toggle to 1. Neighbors with value 0 remain 0; neighbors with value 1 become 0.
  - Clicked as 1: Toggle to 0. Neighbors with value 0 remain 0; neighbors with value 1 become 0.

- **g3**:
  - Clicked as 0: Toggle to 1. Neighbors with value 0 remain 0; neighbors with value 1 become 0.
  - Clicked as 1: Toggle to 0. Neighbors with value 0 remain 0; neighbors with value 1 become 0.

## Terminal Condition
When remaining_clicks reaches 0 and colors exactly match goal_colors, terminal_reward is 1 with end_reason 'click_budget_exhausted'
