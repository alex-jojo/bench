# Q07 K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 in Instance Q07 when the green cards are in a SPLIT position (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify green card positions in the current queue
2. Confirm SPLIT branch condition (one green card in left half, one in right half)
3. Apply K3-specific SPLIT rearrangement rule: move the right green card to position 3, swapping with the card in position 3
4. Construct the new queue state based on the position mapping

## Retrieved Lessons
- From `q07-rearrangement-pattern`: Key-specific permutation rules depend on branch type (BOTH_LEFT/SPLIT/BOTH_RIGHT)
- From `state-prediction-q07-h19`: K3 (G) SPLIT moves right green card to position 3, swapping with position 3 card
- From `state-prediction-q07-h03`: K3 (G) SPLIT behavior is consistent with position-based swapping rules

## Execution Checklist
1. Verify current queue: G23 (pos1), R93 (pos2), B30 (pos3), R67 (pos4), G10 (pos5), B82 (pos6)
2. Confirm green cards at positions 1 (left half) and 5 (right half) = SPLIT case
3. Apply K3 SPLIT rule: 
   - Right green card (G10 at pos5) moves to position 3
   - Card at position 3 (B30) moves to position 5
4. Construct new queue: 
   - Positions 1: G23 
   - Position 2: R93 
   - Position 3: G10 
   - Position 4: R67 
   - Position 5: B30 
   - Position 6: B82

## Cautions
- This rule applies only to K3/SPLIT cases observed in H19 trajectory
- No evidence for K3 behavior in BOTH_LEFT or BOTH_RIGHT cases
- Always validate against current observation before applying rules

Current observations and environment feedback always override this skill.