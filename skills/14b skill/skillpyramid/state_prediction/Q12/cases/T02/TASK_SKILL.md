# Card Queue Prediction for K1-SPLIT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (which inspects blue cards) when the two blue cards are in a SPLIT position (one in left half, one in right half).

## Possible Strategies
1. Identify the two blue cards in the current queue
2. Confirm they are in SPLIT positions (one in positions 1-3, one in 4-6)
3. Apply the K1-SPLIT rearrangement rule from Q12 trajectory evidence

## Retrieved Lessons
- From `state-prediction-q12-h05`: Confirmed that K1 (Blue) with SPLIT branch transforms the queue using the pattern [5,1,2,3,4,6] (original positions 5→1, 1→2, 2→3, 3→4, 4→5, 6→6)
- From `card-position-rearrangement`: Branch type must be accurately determined before applying rules

## Execution Checklist
1. Identify blue cards in current queue: G26, B71, G9, R28, R25, B50 → B71 (pos2) and B50 (pos6)
2. Confirm SPLIT case: pos2 (left half) and pos6 (right half)
3. Apply K1-SPLIT rule from Q12 evidence:
   - New positions: [5,1,2,3,4,6]
   - Map original positions 1-6 to new positions:
     - New pos1 = original pos5 (R25)
     - New pos2 = original pos1 (G26)
     - New pos3 = original pos2 (B71)
     - New pos4 = original pos3 (G9)
     - New pos5 = original pos4 (R28)
     - New pos6 = original pos6 (B50)

## Cautions
- This rule is specific to Q12 instance and K1-SPLIT configuration
- Does not handle unconfirmed cases or different branch types
- Requires exact two blue cards in SPLIT positions (positions 1-3 and 4-6)

Current observations and environment feedback always override this skill.