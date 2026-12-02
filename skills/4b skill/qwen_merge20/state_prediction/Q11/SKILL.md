

```markdown
# Color-Driven Card Rearrangement Skill

## Application Procedure
When pressing a key (K1: R, K2: G, K3: B), identify the two cards of the assigned color. Determine their positions relative to the queue:
- **BOTH_LEFT**: Both cards in positions 1–3.
- **BOTH_RIGHT**: Both cards in positions 4–6.
- **SPLIT**: One card in each half.

Apply the corresponding rearrangement rule. Pressing the key always costs one action, even if the queue remains unchanged.

## Conditional Rules
### 1. **BOTH_LEFT (cards in positions 1–3)**
- **Action**: Move both cards to the right half (positions 4–6), **reversing their order**.
- **Example**: Step 2 (K3, B): B64 (1) and B58 (2) → B58 (2) and B64 (4).

### 2. **BOTH_RIGHT (cards in positions 4–6)**
- **Action**: Move both cards to the left half (positions 1–3), **preserving their order**.
- **Example**: Step 1 (K2, G): G80 (4) and G13 (5) → G80 (3) and G13 (4).

### 3. **SPLIT (one card in each half)**
- **Action**: Move the **left card** to the left half (positions 1–3) and the **right card** to the right half (positions 4–6).
- **Example**: Step 5 (K2, G): G13 (1) and G80 (6) → G13 (1) and G80 (4).

## Unresolved Cases
- **Step 3 (K1, R)**: Both R cards in the right half (R5, R89) are moved to the left and right halves, respectively (R5 → 2, R89 → 6). This contradicts the "BOTH_RIGHT" rule (preserving order), suggesting an untested possibility where one card is moved to the left and the other remains in the right.
- **Step 2 (K2, G)**: Split cards (G38, G71) remain unchanged, conflicting with the general SPLIT rule.
- **Step 4 (K3, B)**: Split cards (B68, B61) are moved to the right half, contradicting the SPLIT rule of moving the left card to the left half.

## Generalized Behavior
- **Same-Half Moves**: When both cards are in the same half, they are moved to the opposite half. This is consistent across most sources, though exceptions exist (e.g., H01's step 3).
- **Split Handling**: The left card is typically moved to the left half, and the right card to the right half. However, some cases (e.g., H02's step 2) show no change, indicating ambiguity.

## Notes
- **Terminal Reward**: Reaching a recorded target ends the attempt with reward 1. Exhausting the budget elsewhere earns 0.
- **Consistency**: The same key and case use the same rearrangement rule. However, edge cases (e.g., overlapping colors, non-opposite-half swaps) remain untested.
- **Action Cost**: Pressing the key always costs one action, even if the queue remains unchanged.

## Conflicts and Ambiguities
- **SPLIT Rule Variability**: Some sources (e.g., H02, H03) indicate that the left card is moved to the front of the left half, while others (e.g., H04, H05) suggest swapping between halves. This remains unresolved.
- **BOTH_RIGHT Exceptions**: H01's step 3 shows a contradiction where both cards in the right half are moved to the left and right halves, conflicting with the general rule of preserving order.

## Conclusion
The skill combines the most consistent rules across sources, while acknowledging unresolved cases and exceptions. The goal is to guide the agent through the queue rearrangement process based on color and card positions, with clear conditions and exceptions noted.
```