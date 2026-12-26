## Email priority classification

### Conditions
1. (c AND d AND e) → P0
2. e → P2
3. d → P2
Default: P3

### Additional rules
- (b AND f) OR (b AND c) → P1
- If a is true, it must be evaluated in conjunction with b or c to trigger P0 (per Cluster 102)
- Conditions are evaluated in strict sequence: check condition 1 first, then condition 2, then condition 3