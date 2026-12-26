# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the new queue configuration after pressing K3 (which inspects color B) when the blue cards are in a SPLIT position case (one in positions 1–3, one in positions 4–6).

## Possible Strategies
1. Identify the two blue cards in the current queue.
2. Verify their positions fall under the SPLIT case (one in left half, one in right half).
3. Apply the K3-SPLIT rule: move the left blue card to position 3 and the right blue card to position 6.
4. Adjust the queue accordingly by swapping the blue cards with the cards originally in positions 3 and 6.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: K3 applies deterministic rules for blue cards based on their spatial distribution. When SPLIT, blue cards are moved to specific positions.
- **state-prediction-q11-h12**: Confirms that pressing K3 when blue cards are SPLIT moves the left blue card to position 3 and the right blue card to position 6.
- **state-prediction-q11-h02**: Provides evidence for K3's behavior on split blue cards, though the exact movement mechanics were ambiguous in earlier observations.

## Execution Checklist
1. **Identify Blue Cards**: Locate both blue cards in the current queue (B39 and B87).
2. **Confirm SPLIT Case**: Verify one blue card is in positions 1–3 (B39 at position 1), and the other is in positions 4–6 (B87 at position 5).
3. **Apply K3-SPLIT Rule**:
   - Move B39 (position 1) to position 3.
   - Move B87 (position 5) to position 6.
   - Swap the cards originally in positions 3 (R58) and 6 (G48) with the blue cards.
4. **Compute Resulting Queue**:
   - Position 1: R58 (from position 3)
   - Position 2: G5 (unchanged)
   - Position 3: B39 (from position 1)
   - Position 4: R87 (unchanged)
   - Position 5: G48 (from position 6)
   - Position 6: B87 (from position 5)

## Cautions
- The exact mechanics of K3's SPLIT case were inferred from limited evidence. Ensure the environment's rules align with the described behavior.
- If the queue transformation does not match the predicted outcome, re-evaluate the rule or consider untested variations (e.g., different swaps or shifts).

Current observations and environment feedback always override this skill.