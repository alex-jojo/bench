# Color-Position Branching Key Rearrangement for K3 (R) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (R) with SPLIT case, moving both R cards to the right half (positions 4–6) based on color-position-branching rules.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Apply the SPLIT case rule for K3 (R): move both R cards to the right half (positions 4–6).  
3. Generate the new queue state by rearranging the R cards accordingly.  

## Retrieved Lessons
- **K3 (R) in SPLIT**: Move both R cards to the right half (positions 4–6) [state-prediction-q10-h05].  
- **Color-specific positional rules**: Ensure R cards are placed in the right half for SPLIT case [state-prediction-q10-h05].  

## Execution Checklist
1. **Identify R cards**: Locate the two R cards in the current queue.  
   - Current queue: B15 (1), R82 (2), B80 (3), G85 (4), R7 (5), G27 (6).  
   - R cards are at positions 2 (left half) and 5 (right half).  

2. **Apply SPLIT rule for K3 (R)**:  
   - Move the left R card (R82 at position 2) to the right half.  
   - The right R card (R7 at position 5) remains in the right half.  

3. **Generate new queue**:  
   - Swap R82 (position 2) with G85 (position 4).  
   - New queue: B15 (1), B80 (2), R82 (3), G85 (4), R7 (5), G27 (6).  

   **Wait**: This results in R82 at position 3 (left half), which contradicts the rule. Correct approach:  
   - Move R82 from position 2 to position 4 (right half).  
   - New queue: B15 (1), B80 (2), G85 (3), R82 (4), R7 (5), G27 (6).  

   **Final queue**: [B15, B80, G85, R82, R7, G27].  

## Cautions
- Conflicting rules (e.g., swapping vs. moving to right half) may require manual adjustment.  
- Always verify the final queue against the rule definitions in retrieved skills.  
- The same key and branch use consistent rules across all instances.  

Current observations and environment feedback always override this skill.