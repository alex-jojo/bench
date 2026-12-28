

### Glyph Transition Rules

- **g1**: If clicked cell is 0, flip to 1. Neighbors: 
  - 00 → 1
  - 01 → 0
  - 10 → 1
  - 11 → 0

- **g2**: If clicked cell is 0, flip to 1. Neighbors: 
  - 00 → 1
  - 01 → 1
  - 10 → 0
  - 11 → 0

- **g3**: If clicked cell is 0, flip to 1. Neighbors: 
  - 00 → 1
  - 01 → 0
  - 10 → 0
  - 11 → 1

### Stencil Effects

- **self**: No neighbors affected
- **up**: A
- **down**: C
- **left**: B
- **right**: D
- **up_left**: A
- **up_right**: C
- **down_left**: G
- **down_right**: I
- **compound**: Apply effects to each component stencil separately

### Click Precedence

1. Check clicked cell's value (0/1)
2. Apply glyph-specific transition rule
3. Determine affected neighbors via stencil
4. Apply neighbor_table_00_01_10_11 using original values
5. Flip clicked cell if glyph requires it
6. Apply all changes simultaneously

### Goal Matching

Final colors must exactly match goal_colors. Terminal reward is 1 only if:
- All cells match goal_colors
- Click budget is exhausted
- No intermediate rewards are given
