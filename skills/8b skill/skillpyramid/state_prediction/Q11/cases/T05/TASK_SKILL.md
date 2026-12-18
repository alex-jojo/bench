# Predict K3 Split Rearrangement for B Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the B cards are in a split position case, using established rearrangement rules for K3/B.

## Possible Strategies
1. Identify B card positions in the current queue
2. Apply the split case rule for K3 (B) to determine new positions
3. Generate the new queue order based on the rule

## Retrieved Lessons
- **K3 (B) Split Case Rule**: Move the left B card to position 2 and the right B card to position 5 (as observed in trajectory H03 step 3)
- **Consistent Application**: The same key and case always use the same transformation
- **Action Cost**: Even if the queue appears unchanged, the action still costs one budget

## Execution Checklist
- **Verify B Positions**: Confirm both B cards are in split case (one in 1-3, one in 4-6)
- **Apply Rule**: 
  - Move left B (position 1) to position 2
  - Leave right B (position 5) unchanged
- **Generate New Queue**: 
  - Position 1: G5 (unchanged)
  - Position 2: B39 (moved from 1)
  - Position 3: R58 (unchanged)
  - Position 4: R87 (unchanged)
  - Position 5: B87 (unchanged)
  - Position 6: G48 (unchanged)

## Cautions
- Ensure the split case detection is accurate before applying the rule
- Verify the rule applies consistently across different split configurations
- Be aware that actions may appear unchanged but still consume budget

Current observations and environment feedback always override this skill.