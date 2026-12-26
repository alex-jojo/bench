

## Color Position Analysis
Before selecting a key, explicitly locate both cards of the target color and determine their positions relative to the queue's midpoint (positions 1-3 vs 4-6).

## Case Classification Protocol
Use these criteria:
- **BOTH_LEFT**: both cards in positions 1-3
- **BOTH_RIGHT**: both cards in positions 4-6
- **SPLIT**: one card in 1-3 and one in 4-6

## Rule Application Matrix
Each key-case combination has a fixed rearrangement rule. Maintain a lookup table mapping key-case pairs (e.g., K3+BOTH_LEFT) to specific rules. Example rules:
- K3+BOTH_LEFT: swap leftmost with third position
- K2+SPLIT: move right card to position 2

## Color-Key Mapping Strategy
Always select the key corresponding to the color of cards needing rearrangement (K1=Blue, K2=Green, K3=Red) to leverage deterministic transformation rules.
