# Predict K3 Split Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Blue) with a SPLIT case, ensuring Blue cards are repositioned according to the rule table.

## Possible Strategies
1. **Identify Blue cards** in the current queue.  
2. **Determine the branch** (SPLIT) based on their positions.  
3. **Apply the K3/SPLIT rule** from the rule table: move both Blue cards to positions 3 and 5.  
4. **Generate the new queue** by rearranging the Blue cards.

## Retrieved Lessons
- **color-driven-card-rearrangement**: SPLIT cases require moving the right card to the left half and the left card to the right half.  
- **state-prediction-q04-h14**: K3/SPLIT moves Blue cards to positions 3 and 5.  

## Execution Checklist
1. **Locate Blue cards**: B71 (pos1), B52 (pos6).  
2. **Verify SPLIT case**: One Blue in left half (pos1), one in right half (pos6).  
3. **Apply rule**: Move B52 (right) to pos3, B71 (left) to pos5.  
4. **Update queue**:  
   - New positions: B52 (pos3), B71 (pos5).  
   - Final queue: [G51, R45, B52, R71, B71, G42].  

## Cautions
- Assumes the rule table defines K3/SPLIT as moving Blue cards to positions 3 and 5.  
- Overrides any conflicting rules if environment feedback contradicts this.  
- Current observation and environment feedback always override this skill.