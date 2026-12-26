

**Key-Specific Rearrangement Rules**

### Branch Determination
For any key, determine the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) by checking if both inspected cards are in positions 1-3, 4-6, or split between halves. This determines the applicable rearrangement rule for that key.

### K1 (B) Rules
- **BOTH_LEFT**: Source order `[4,1,2,3,5,6]`
- **SPLIT**: Source order `[5,1,2,3,4,6]`
- **BOTH_RIGHT**: Source order `[1,4,3,2,5,6]`

### K2 (R) Rules
- **BOTH_LEFT**: Source order `[4,1,2,3,5,6]`
- **SPLIT**: Source order `[5,1,2,3,4,6]`
- **BOTH_RIGHT**: Source order `[1,3,4,2,5,6]`

### K3 (G) Rules
- **BOTH_LEFT**: Source order `[2,3,4,5,6,1]`
- **BOTH_RIGHT**: Source order `[1,2,3,5,6,4]`
- **SPLIT**: Source order `[1,2,6,4,5,3]`
