

## Position Validation Rule
Before applying any key action, explicitly verify both cards of the key's color:
1. Check if both are in positions 1-3 → use BOTH_LEFT
2. Check if both are in positions 4-6 → use BOTH_RIGHT
3. Otherwise use SPLIT
This ensures correct rearrangement strategy selection.

## Color-Mapped Key Selection
Use keys K1 (blue), K2 (red), K3 (green) based on their inspection color assignments. This enables targeted manipulation of card groups.

## Goal Verification
After every action, immediately check if the current queue matches the goal. If yes, terminate successfully.

Systematically process colors in the order of K1 → K2 → K3, ensuring each color's cards are fully rearranged before moving to the next key.
