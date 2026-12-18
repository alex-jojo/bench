# Key-Specific Rearrangement for K1 (G) in Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Green) when the G cards are in a split position case (one in left half, one in right half).

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Apply the split-case transformation rule for K1: move the left G card to position 1 and the right G card to position 6.
3. Reconstruct the queue by rearranging the cards according to the defined rule.

## Retrieved Lessons
- **card-position-based-rearrangement**: Use position-specific transformations (BOTH_LEFT/BOTH_RIGHT/SPLIT) to rearrange the queue.
- **state-prediction-q08-h18**: For K1 (G) in SPLIT, move left G to position 1 and right G to position 6.
- **state-prediction-q08-h01**: Apply key-specific rules overriding shared logic for precise transformations.

## Execution Checklist
- **Step 1: Locate G Cards**  
  - Current queue: [R90, G81, B46, G83, R53, B68]  
  - G81 is in position 2 (left half), G83 is in position 4 (right half) → **SPLIT case confirmed**.

- **Step 2: Apply Split Rule for K1**  
  - Move left G (G81 at position 2) to position 1.  
  - Move right G (G83 at position 4) to position 6.  
  - Other cards remain in their original positions except for the displaced slots.

- **Step 3: Reconstruct Queue**  
  - New queue order: [G81 (from pos2), R90 (original pos1), B46 (pos3), R53 (pos5), B68 (pos6), G83 (from pos4)].

## Cautions
- Ensure no other cards are modified beyond the specified G card movements.  
- Verify the split-case rule is explicitly applied for K1, as shared logic may vary for other keys.  
- The queue length must remain 6 cards after rearrangement.