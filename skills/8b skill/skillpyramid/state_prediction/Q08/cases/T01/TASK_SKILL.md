# Key-Specific Rearrangement for K3 (B) in BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply color-specific rearrangement rules for K3 (Blue) when both cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
1. Identify both B cards in the queue
2. Apply the BOTH_LEFT transformation rule for K3
3. Compute the new queue order after rearrangement

## Retrieved Lessons
- **card-position-based-rearrangement**: For BOTH_LEFT cases, move the right card to position 6 while keeping the left card in its original position.
- **state-prediction-q08-h18**: K3 (B) transformation rules override shared logic when explicitly defined.
- **state-prediction-q08-h06**: Confirms K3's split case behavior but notes unresolved BOTH_LEFT rules.

## Execution Checklist
1. **Identify B Cards**: Locate both blue cards in the current queue.  
   - Current queue: B25 (pos1), R2 (pos2), B61 (pos3), G98 (pos4), G14 (pos5), R30 (pos6)  
   - B cards at positions 1 and 3 → BOTH_LEFT case  

2. **Apply Transformation**:  
   - Move right B card (B61 at pos3) to position 6  
   - Keep left B card (B25 at pos1) in place  

3. **Form New Queue**:  
   - New order: [B25, R2, G98, G14, R30, B61]  

## Cautions
- Assumes the rule table for K3's BOTH_LEFT case follows the shared position-based logic.  
- If transformation rules are ambiguous, verify with environment feedback before executing.  
- This skill is specific to the given case; other position cases (BOTH_RIGHT/SPLIT) require different strategies.  

Current observations and environment feedback always override this skill.