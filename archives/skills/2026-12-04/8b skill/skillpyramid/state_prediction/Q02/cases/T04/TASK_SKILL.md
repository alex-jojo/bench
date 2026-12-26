# Color-Based K3 Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with BOTH_RIGHT position case.

## Possible Strategies
1. Confirm both R cards are in positions 4-6 (BOTH_RIGHT)
2. Execute color-specific rearrangement for R with BOTH_RIGHT case
3. Predict resulting queue configuration

## Retrieved Lessons
- **K3 (R) - BOTH_RIGHT**: Move leftmost R card to front of queue (position 1)
- **BOTH_RIGHT general rule**: Target color cards shift to left half, with leftmost card moving to position 1
- **Consistent behavior**: Same key-case pair produces identical outcomes across trials

## Execution Checklist
1. **Verify Position Case**: Confirm both R cards are in positions 4-6
   - Current queue: R58 (pos4), R25 (pos6) → BOTH_RIGHT
2. **Apply Rearrangement Rule**: 
   - Move leftmost R card (R58 at pos4) to position 1
   - Keep rightmost R card (R25 at pos6) in place
3. **Predict New Queue**: 
   - New order: [R58, G9, B40, G36, B9, R25]

## Cautions
- Assumes action_space supports direct card movement
- Requires valid position case verification
- Untested cases (e.g., K3 in SPLIT) may require additional validation
Current observations and environment feedback always override this skill.