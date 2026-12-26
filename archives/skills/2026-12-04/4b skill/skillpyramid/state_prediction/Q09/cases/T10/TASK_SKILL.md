# Predict Queue After K1 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color R) with a SPLIT position case, based on color-position rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Verify their positions to confirm the SPLIT case (one in left half, one in right half).  
3. Apply the rule for SPLIT case: move both R cards to the left half (positions 1–3).  
4. Swap the R cards between halves to ensure both are in the left half.  

## Retrieved Lessons
- **key-driven-color-position-rearrangement**: SPLIT case requires moving both cards to the left half.  
- **state-prediction-q09-h10**: SPLIT case involves swapping positions to align with the key’s color-specific rule.  
- **state-prediction-q09-h07**: SPLIT case moves cards to the left half, overriding split positions.  

## Execution Checklist
- **Locate R cards**: Check positions of R96 (position 1) and R66 (position 4).  
- **Confirm SPLIT case**: One card in left half (position 1), one in right half (position 4).  
- **Apply rearrangement**: Swap R66 (position 4) with B40 (position 3) to move both R cards to the left half.  
- **Output predicted queue**: [R96, B84, R66, B40, G37, G4].  

## Cautions
- Position case rules are fixed per key/case combination.  
- Unchanged queues still consume budget.  
- Ambiguity in split case rules may require further observation.  

Current observations and environment feedback always override this skill.