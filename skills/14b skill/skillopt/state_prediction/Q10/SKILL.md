

### Unified Rearrangement Rules

**K1 (G):**
- **BOTH_LEFT**: [3,2,1,4,5,6] (H05/Patch 3)
- **SPLIT**: [1,2,3,4,5,6] (identity, H05)
- **BOTH_RIGHT**: [1,2,3,5,6,4] (Patch 2/Patch 3)

**K2 (B):**
- **BOTH_LEFT**: [1,2,5,4,3,6] (H05/Patch 3)
- **SPLIT**: [1,3,4,5,6,2] (Patch 2/Patch 3)
- **BOTH_RIGHT**: [4,1,2,3,5,6] (H05) / [1,2,3,5,6,4] (Patch 2/Patch 3)

**K3 (R):**
- **BOTH_LEFT**: [2,3,4,5,6,1] (H18/Patch 1)
- **SPLIT**: [5,1,2,3,4,6] (H19/Patch 1)
- **BOTH_RIGHT**: [1,6,3,4,5,2] (H19/Patch 1)

> Note: Conflicts in K2/BOTH_RIGHT are preserved with sources. All other branches have consistent rules across failure and success groups.
