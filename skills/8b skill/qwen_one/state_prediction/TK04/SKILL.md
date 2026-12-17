

```markdown
## Skill: Valve Delta Rules for Four-Tank System

### Supported Rules
For each valve and comparison case, the delta vector is applied to all four tanks in [A, B, C, D] order. The rules are:

#### V1 (A and B):
- **LOW (A < B)**: `[0, +1, 0, 0]`  
  *Example: H02 Step 1 (A=5 < B=6 → B increases by 1).*
- **HIGH (A > B)**: `[+1, 0, 0, 0]`  
  *Example: H03 Step 1 (A=7 > B=6 → A increases by 1).*
- **EQUAL (A = B)**: `[-1, 0, 0, 0]`  
  *Example: H05 Step 2 (A=4 = B=4 → A decreases by 1).*

#### V2 (B and C):
- **LOW (B < C)**: `[0, 0, +1, 0]`  
  *Example: H07 Step 5 (B=11 > C=8 → B decreases, C increases).*
- **HIGH (B > C)**: `[0, -1, +1, 0]`  
  *Example: H02 Step 2 (B=7 > C=2 → B decreases, C increases).*
- **EQUAL (B = C)**: `[0, +1, +1, 0]`  
  *Example: H04 Step 1 (B=6 = C=6 → B and C increase by 1).*

#### V3 (C and D):
- **LOW (C < D)**: `[0, 0, +1, -1]`  
  *Example: H03 Step 2 (C=1 < D=10 → C increases, D decreases).*
- **HIGH (C > D)**: `[0, 0, -1, +1]`  
  *Example: H01 Step 1 (C=2 = D=2 → D increases by 1).*
- **EQUAL (C = D)**: `[0, 0, 0, +1]`  
  *Example: H01 Step 1 (C=2 = D=2 → D increases by 1).*

### Unresolved Cases
- **H06 Step 1**: Valve V2 opened with B=5 < C=9 (LOW), but after state shows no change to B or C, suggesting potential inconsistency. This may be an outlier or require further validation.

### Application
1. **Identify the valve** and compare its connected tanks.
2. **Determine comparison_case** (HIGH, EQUAL, LOW).
3. **Apply the delta vector** to all four tanks, ensuring levels ≥ 0.
4. **Validate** against observed transitions in trajectories like H01, H02, and H05.
```