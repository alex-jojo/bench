# K2 Split Case Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the K2 split case rule to rearrange blue cards in the queue when they are split between the left and right halves.

## Possible Strategies
1. Identify both blue cards in the queue.
2. Verify their positions meet the SPLIT criteria (one in 1-3, one in 4-6).
3. Execute the split rearrangement rule for K2: move the left card to the right half while leaving the right card in place.

## Retrieved Lessons
- **state-prediction-q10-h13**: K2 Split Rearrangement Rule using position-based logic (move left card to right half).
- **position-based-card-rearrangement**: Atomic skill for color-specific position case handling (SPLIT case: move left card to right half).

## Execution Checklist
- **Step 1: Identify Blue Cards**  
  - Current queue: [B26, G93, R22, G47, R78, B62]  
  - Blue cards: B26 (position 1), B62 (position 6)  

- **Step 2: Verify SPLIT Case**  
  - B26 is in the left half (positions 1–3), B62 is in the right half (positions 4–6) → Valid SPLIT case  

- **Step 3: Apply K2 Split Rule**  
  - Move left card (B26 at position 1) to the right half.  
  - Leave right card (B62 at position 6) in place.  
  - Resulting queue: [G93, R22, G47, B26, R78, B62]  

## Cautions
- Assumes the split case rule applies consistently for K2.  
- Requires confirmation of SPLIT case validity.  
- Depends on action_space for execution (no direct commands provided).  
- Same key-case pair (K2/SPLIT) uses consistent rearrangement logic.