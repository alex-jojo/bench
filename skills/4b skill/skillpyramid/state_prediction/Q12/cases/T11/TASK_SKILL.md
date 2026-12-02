# Color-Specific Key-Driven Card Rearrangement Based on Positional Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common pattern of using color-specific keys (K1: B, K2: G, K3: R) to rearrange cards based on their positions in the queue. This skill unifies the shared functionality of all lower-level skills, which implement specific rules for rearranging cards based on positional cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. **Identify Target Color**: Map the key to its inspected color (K1: B, K2: G, K3: R).
2. **Locate Target Cards**: Find the two cards of the target color in the queue.
3. **Determine Positional Case**: 
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
4. **Apply Rearrangement Rule**:
   - **BOTH_LEFT/BOTH_RIGHT**: Swap the two cards within the same half.
   - **SPLIT**: Swap the cards to opposite halves (e.g., move the left card to the right half and the right card to the left half).
5. **Modify Queue**: Adjust the queue according to the rule, ensuring the two cards of the target color are rearranged as specified.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement-based-on-positional-cases**: Unifies the shared functionality of all lower-level skills for color-specific key presses.
- **color-specific-key-driven-card-rearrangement**: Provides detailed rules for rearranging cards based on positional cases.
- **state-prediction-q12-h19**: Confirms that for K2 (G) in BOTH_RIGHT, the rule is to swap cards within the same half.

## Execution Checklist
- **Identify Target Color**: K2 corresponds to green (G).
- **Locate Target Cards**: In the current queue, G27 is at position 4, G99 is at position 6.
- **Determine Positional Case**: Both cards are in positions 4–6 → BOTH_RIGHT.
- **Apply Rearrangement Rule**: Swap the two green cards within the same half.
- **Modify Queue**: Swap G27 (pos4) and G99 (pos6).

## Cautions
- Ensure the positional case matches the actual positions of the inspected color in the queue.
- The same key and case use consistent rearrangement rules.
- Pressing a key that leaves the queue unchanged still costs an action.
- Ambiguities in rules for certain cases (e.g., K2 in BOTH_RIGHT) may require further evidence.

Current observations and environment feedback always override this skill.