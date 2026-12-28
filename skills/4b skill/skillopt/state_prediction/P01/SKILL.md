

### Glyph Transition Rules

**g1**:
- Click 0 → flip to 1
- Click 1 → flip to 0

**g2**:
- Click 0 → flip to 1
- Click 1 → flip to 0

**g3**:
- Click 0 → flip to 1
- Click 1 → flip to 0

### Neighbor Table Rules
- **g1**: (0,1)=1, (0,1)=1
- **g3**: (1,1)=0, (1,0)=1
- **g2**: (0,0)=0, (0,1)=1, (1,0)=0, (1,1)=1

### State Transition Rules
For any click:
1. Check clicked cell's glyph and current value
2. Apply glyph-specific flip (0→1 or 1→0)
3. For each neighbor:
   a. Use original clicked value and original neighbor value
   b. Look up neighbor_table[clicked][neighbor] for (clicked, neighbor)
   c. Update neighbor to the value from the table
4. Apply all changes simultaneously to original state
5. Decrement remaining_clicks by 1

### Click Sequence Constraints
- Must reach goal colors exactly
- Clicks must be within remaining_clicks
- Terminal reward is 1 only if final state matches goal
- No intermediate rewards
- All changes apply to original board state

### Validation Rules
- Final state must match goal_colors exactly
- Terminal reward is 1 if goal matched, 0 otherwise
- Click budget is exhausted if remaining_clicks reaches 0 before goal is achieved
- All transitions must follow glyph-specific rules and neighbor_table logic
