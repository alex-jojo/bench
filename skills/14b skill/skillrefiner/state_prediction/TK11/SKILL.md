---
name: tk11-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Valve-specific delta rules (confirmed by observations)

**V1**
- **EQUAL (A = B):** [-1, +1, 0, 0] (H11-1, H03-4, H03-6, H05-1)
- **LOW (A < B):** [1, -1, 0, +1] (H11-3, H03-3, H03-5, H03-7)
- **HIGH (A > B):** [0, +1, 0, 0] (H12-5, H19-4, H20-3-4)

**V2**
- **EQUAL (B = C):** [1, -1, 0, +1] (H12-1, H20-1)
- **LOW (B < C):** [0, -1, 0, +1] (H11-4, H19-1-2-6, H20-2)
- **HIGH (B > C):** [0, 0, 0, -1] (H11-2, H12-4, H15-1, H18-1-3-5)

**V3**
- **EQUAL (C = D):** [0, -1, +1, -1] (H13-3-6, H02-1, H04-1, H09-1)
- **LOW (C < D):** [0, +1, 0, 0] (H11-7, H12-2, H17-1-3, H19-5, H20-5)
- **HIGH (C > D):** [0, -1, -1, 0] (H11-2, H12-2, H13-1-2-4-5, H16-1-2-3, H18-2-4, H19-3)

### Application rules
1. Identify the specified valve (action) and compare the pre-action state:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
2. Use the corresponding delta vector for the comparison case.
3. Apply all four deltas simultaneously: next_state[i] = max(0, before[i] + delta[i]).

### Unresolved cases
- V1 HIGH: Confirmed by H12-5, H19-4, H20-3-4 (no conflicts)
- V2 EQUAL: Confirmed by H12-1, H20-1 (no conflicts)
- V3 EQUAL/LOW/HIGH: Fully resolved (H02, H04, H09, H13, H19)

### Key observations
- V1 LOW in H03-3/5/7 and H11-3 applies [1,-1,0,+1] (A↑, B↓, D↑)
- V2 HIGH in H18-1-3-5 and H15-1 applies [0,0,0,-1] (D↓)
- V3 EQUAL in H09-1 and H13-3-6 applies [0,-1,+1,-1] (B↓, C↑, D↓)
- V1 EQUAL in H03-4/6 and H11-1 applies [-1,+1,0,0] (A↓, B↑)
- V2 LOW in H19-1-2-6 and H20-2 applies [0,-1,0,+1] (B↓, D↑)
- V3 HIGH in H13-1-2-4-5 and H18-2-4 applies [0,-1,-1,0] (B↓, C↓)
