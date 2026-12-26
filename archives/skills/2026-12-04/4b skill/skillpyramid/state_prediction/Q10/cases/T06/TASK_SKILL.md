# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color R in BOTH_RIGHT case, using color-driven rearrangement rules.

## Possible Strategies
1. Identify both R cards in the current queue.
2. Confirm their positions fall in BOTH_RIGHT case (positions 4–6).
3. Apply K3 color rearrangement logic (swap cards if in same half, move to back if in right half).
4. Generate predicted queue state.

## Retrieved Lessons
- **state-prediction-q10-h16**: Color-driven rearrangement rules for BOTH_LEFT, BOTH_RIGHT, and SPLIT cases.
- **state-prediction-q10-h04**: Post-press queue prediction via color-specific swaps.
- **state-prediction-q10-h14**: Case-based positioning logic for key presses.

## Execution Checklist
1. **Locate R cards**: Identify both R cards in the current queue.  
   - Current queue: R63 (position 4), R84 (position 5).  
2. **Confirm case**: Both R cards are in positions 4–6 → **BOTH_RIGHT** case.  
3. **Apply K3 logic**:  
   - For BOTH_RIGHT, swap adjacent R cards (positions 4 and 5).  
   - Result: R63 (position 4) ↔ R84 (position 5).  
4. **Generate predicted queue**:  
   - New queue: G78 B60 B27 R84 R63 G1.  

## Cautions
- Exact rearrangement rules depend on internal logic not fully specified in context.  
- Verify position checks before applying transformations.  
- If cards are not adjacent, the rule may require additional steps (e.g., moving to back).  

Current observations and environment feedback always override this skill.