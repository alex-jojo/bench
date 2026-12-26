

### Key-Case Rearrangement Rules

**K1 (Red)**
- **BOTH_LEFT**: [1,2,3,4,5,6] (source: success, support 2)
- **SPLIT**: [3,1,2,4,5,6] (source: failure, support 4)
- **BOTH_RIGHT**: [1,5,3,4,2,6] (source: failure, support 4)

**K2 (Green)**
- **BOTH_LEFT**: [6,1,2,3,4,5] (source: success, support 2)
- **SPLIT**: [1,2,3,6,5,4] (source: failure, support 4)
- **BOTH_RIGHT**: [2,3,4,5,6,1] (source: success, support 4)

**K3 (Blue)**
- **BOTH_LEFT**: [4,2,3,1,5,6] (source: failure, support 4)
- **SPLIT**: [1,3,4,5,6,2] (source: success, support 4)
- **BOTH_RIGHT**: [1,2,6,4,5,3] (source: success, support 4)

### Permutation Details
- **K1-SPLIT**: Copy positions [3,1,2,4,5,6]
- **K2-SPLIT**: Copy positions [1,2,3,6,5,4]
- **K3-SPLIT**: Copy positions [1,3,4,5,6,2]
- **K2-BOTH_RIGHT**: Copy positions [2,3,4,5,6,1]
- **K3-BOTH_RIGHT**: Copy positions [1,2,6,4,5,3]
