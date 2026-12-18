

## Key-Color Mapping
- **K1 (R)**: Only affects red cards (R\d+). Using K1 for non-red cards has no effect.
- **K2 (G)**: Only affects green cards (G\d+). Using K2 for non-green cards has no effect.
- **K3 (B)**: Only affects blue cards (B\d+). Using K3 for non-blue cards has no effect.

## Position Detection Logic
- **BOTH_LEFT**: Both cards in positions 1-3
- **BOTH_RIGHT**: Both cards in positions 4-6
- **SPLIT**: One card in 1-3, one in 4-6

## K1 (Red) Rearrangement Rules
- **BOTH_LEFT**: Move to 1 and 3
- **BOTH_RIGHT**: Move to 1 and 2
- **SPLIT**: Move left to 1, right to 6

## K3 (Blue) Rearrangement Rules
- **BOTH_LEFT**: Move to 4 and 6
- **BOTH_RIGHT**: Move to 5 and 6
- **SPLIT**: Move left to 4, right to 6
