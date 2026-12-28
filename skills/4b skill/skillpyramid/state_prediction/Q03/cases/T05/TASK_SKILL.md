# Color-Based Queue Rearrangement for K1 (G) in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a unified framework for color-inspection-triggered queue rearrangements, enabling hierarchical reuse of patterns without merging or replacing individual skills.

## Possible Strategies
1. **Identify G Cards**: Locate both instances of color G in the current queue.
2. **Determine Position Case**: Check if the G cards are split (one in each half) or grouped (both in same half).
3. **Apply SPLIT Rule**: Move the left G card to the front (position 1) while preserving the other G card's position.
4. **Generate Next State**: Rearrange the queue according to the rule, maintaining six distinct card IDs.

## Retrieved Lessons
- **color-based-queue-manipulation-pattern**: Case-based rearrangement logic for color inspections.
- **state-prediction-q03-h02**: K1 (G) in SPLIT case requires moving the left G to front.
- **state-prediction-q03-h11**: K1 (G) in SPLIT moves left G to front, aligning with observed trajectories.

## Execution Checklist
1. **Locate G Cards**: Check positions of both G cards in the current queue.
   - Current queue: B1 (1), G94 (2), B30 (3), R58 (4), R74 (5), G1 (6).
   - G cards at positions 2 and 6 → SPLIT case.
2. **Apply SPLIT Rule**: Move left G (position 2) to front (position 1).
3. **Update Queue**: Rearrange the queue by swapping position 1 and 2.
   - New queue: [G94, B1, B30, R58, R74, G1].

## Cautions
- Assumes SPLIT case rule applies consistently; validates color identification before rearrangement.
- Confirms that the rule for K1 (G) in SPLIT moves the left G to front, as per observed trajectories.
- Ensures the queue remains six distinct card IDs after rearrangement.

Current observations and environment feedback always override this skill.