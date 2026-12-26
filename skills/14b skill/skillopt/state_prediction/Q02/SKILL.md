

**Consolidated Rearrangement Rules**

| Key | Branch     | Source Order       | Description                     | Support |
|-----|------------|--------------------|----------------------------------|---------|
| K1  | BOTH_LEFT  | [1,3,2,4,5,6]      | Swap positions 2 ↔ 3             | 4       |
| K1  | SPLIT      | [2,1,4,3,5,6]      | Swap positions 1 ↔ 2 and 3 ↔ 4   | 4       |
| K2  | BOTH_RIGHT | [1,2,4,3,6,5]      | Swap positions 3 ↔ 4 and 5 ↔ 6   | 4       |
| K3  | SPLIT      | [2,1,3,5,4,6]      | Swap positions 1 ↔ 2 and 4 ↔ 5   | 4       |
| K3  | BOTH_RIGHT | [1,2,4,3,5,6]      | Swap positions 4 ↔ 5             | 4       |

**Unresolved Conflicts**:
- K1/BOTH_LEFT: [1,3,2,4,5,6] (Patch 1) vs [1,3,4,5,6,2] (Patch 3)
- K3/BOTH_LEFT: No explicit rule in Patch 1 vs [4,1,2,5,6,3] (Patch 3)
