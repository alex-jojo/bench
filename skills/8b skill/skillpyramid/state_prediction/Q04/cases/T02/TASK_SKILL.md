# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when both inspected color (R) cards are in the right half (positions 4-6).

## Possible Strategies
- Apply the BOTH_RIGHT rule for K1 (R): swap the two R cards within the right half (positions 4-6).

## Retrieved Lessons
- **state-prediction-q04-h12**: Pressing a key swaps both cards of the inspected color within their half (BOTH_LEFT/BOTH_RIGHT). For BOTH_RIGHT, swap cards in positions 4-6.
- **state-prediction-q04-h08**: For BOTH_LEFT/BOTH_RIGHT, swap cards within their respective half. This applies to K1's R cards in the right half.
- **split-case-right-to-left**: Not applicable here since the case is BOTH_RIGHT, not SPLIT.

## Execution Checklist
1. **Confirm position case**: Verify both R cards are in positions 4-6 (right half).  
   - Current queue: positions 4-6 are B53, R13, R43. Both R cards are in the right half.  
2. **Execute swap**: Swap the two R cards within the right half.  
   - Before: R13 (position 5), R43 (position 6).  
   - After: R43 (position 5), R13 (position 6).  
3. **Predict new queue**:  
   - Final queue: G83 B68 G92 B53 R43 R13.

## Cautions
- Assumes the BOTH_RIGHT rule applies directly (no SPLIT or BOTH_LEFT interference).  
- Action costs 1 budget even if the queue appears unchanged (e.g., symmetric swaps).  
- Verify the swap occurs within the right half; no cards move to the left half.  
Current observations and environment feedback always override this skill.