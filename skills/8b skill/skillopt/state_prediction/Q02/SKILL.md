

## Key Rearrangement Rules

### K1 (B)
- **BOTH_LEFT**: Move left B to 1, right B to 4
- **BOTH_RIGHT**: Move left B to 3, right B to 5
- **SPLIT**: Move left B to 2, right B to 4

### K2 (G)
- **BOTH_LEFT**: Move left G to 1, right G to 2
- **BOTH_RIGHT**: Move left G to 3, right G to 5
- **SPLIT**: Move left G to 6, right G remains

### K3 (R)
- **BOTH_LEFT**: Move left R to 1, right R to 2
- **BOTH_RIGHT**: Move left R to 1, right R remains
- **SPLIT**: Move left R to 2, right R remains

### General Application
- Apply case-specific rules based on initial card positions: BOTH_LEFT (both in 1-3), BOTH_RIGHT (both in 4-6), SPLIT (one in each half). Actions preserve card IDs and cost 1 budget each.

## Rule: Case Detection
- **BOTH_LEFT**: Both cards in positions 1-3
- **BOTH_RIGHT**: Both cards in positions 4-6
- **SPLIT**: One card in 1-3, one in 4-6
- Use this detection to apply the corresponding rearrangement rule for each key.
