

# Valve Delta Rules and Application Procedure for TK08

## Application Procedure

1. **Identify the specified valve (action)**: V1 (A & B), V2 (B & C), or V3 (C & D).  
2. **Determine comparison_case** by comparing the connected tanks:  
   - **LOW**: Left tank < Right tank  
   - **EQUAL**: Left tank = Right tank  
   - **HIGH**: Left tank > Right tank  
3. **Fetch the delta vector** from the rule table below. If the comparison_case is unresolved, use the fallback rules or mark as unknown.  
4. **Apply the delta vector** to all four tanks [A, B, C, D] simultaneously.  
5. **Clamp all values ≥ 0** (set to 0 if negative).  

---

## Rule Table (Supported Cases)

| Valve | Comparison Case | Delta Vector | Example | Notes |
|-------|-----------------|--------------|---------|-------|
| **V1 (A & B)** | **LOW (A < B)** | `[0, -1, 0, +1]` | H01 Step 1: `[3,4,2,6] → [3,3,2,7]` | Consistent across H01, H02, H03, H04, H08, H15 |
| **V1** | **EQUAL (A = B)** | `[+1, -1, -1, 0]` | H01 Step 2: `[3,3,4,6] → [4,2,3,6]` | Confirmed in H01, H05, H08 |
| **V1** | **HIGH (A > B)** | `[0, +1, 0, 0]` | H01 Step 3: `[4,2,3,6] → [4,3,3,6]` | Confirmed in H01, H05, H08 |
| **V2 (B & C)** | **HIGH (B > C)** | `[-1, +1, -1, 0]` | H04 Step 2: `[5,8,2,9] → [4,9,1,9]` | Confirmed in H04, H08, H15 |
| **V2** | **LOW (B < C)** | `[0, -1, +1, 0]` | H17 Step 3: `[9,6,7,10] → [9,5,7,10]` | Inferred via symmetry (H17) |
| **V3 (C & D)** | **LOW (C < D)** | `[-1, 0, -1, +1]` | H01 Step 4: `[3,3,3,6] → [3,3,2,7]` | Confirmed in H01, H03, H04, H08, H15 |
| **V3** | **HIGH (C > D)** | `[-1, 0, 0, -1]` | H17 Step 2: `[8,6,3,7] → [7,6,3,6]` | Confirmed in H17, H18, H20 |

---

## Unresolved Cases

| Valve | Comparison Case | Status | Notes |
|-------|-----------------|--------|-------|
| **V1** | **EQUAL (A = B)** | **Unresolved** | Conflicts in H07 (inconsistent deltas) |
| **V1** | **HIGH (A > B)** | **Unresolved** | Only confirmed in H01, H05, H08; no new data |
| **V2** | **EQUAL (B = C)** | **Unresolved** | No observed examples; H02 suggests `[-1, -1, 0, 0]` |
| **V2** | **LOW (B < C)** | **Unresolved** | Inferred via symmetry; no direct evidence |
| **V3** | **EQUAL (C = D)** | **Unresolved** | H06 suggests `[+1, 0, 0, 0]`; H12 suggests `[1, 0, 0, 0]` |
| **V3** | **HIGH (C > D)** | **Unresolved** | Confirmed in H17, H18, H20; no contradictions |

---

## Key Constraints and Notes

1. **Delta Application**: All deltas apply to **all four tanks** simultaneously, even if not directly connected.  
   - Example: Opening V1 (A & B) affects D (Δ = +1 in H01).  
2. **Clamping**: Resulting levels cannot be negative. Set to 0 if negative.  
3. **Comparison Logic**:  
   - V1 compares A & B, V2 compares B & C, V3 compares C & D.  
   - Use the **original before state** to determine comparison_case.  
4. **Fallback Rules**: For unresolved cases, use symmetry or prior patterns (e.g., V2 LOW = -1 to B, +1 to C).  
5. **Trajectory Evidence**:  
   - Confirmed rules are based on multiple sources (H01–H20).  
   - Unresolved cases require additional testing or explicit rules.  

---

## Example Workflow

**Input**:  
- `before = [5, 3, 2, 4]`  
- `action = V2`  

**Steps**:  
1. **Valve**: V2 (B & C)  
2. **Comparison**: B=3 < C=2 → **LOW**  
3. **Delta**: `[0, -1, +1, 0]` (from symmetry)  
4. **Apply**:  
   - A: 5 + 0 = 5  
   - B: 3 + (-1) = 2  
   - C: 2 + 1 = 3  
   - D: 4 + 0 = 4  
5. **Clamp**: All values ≥ 0 → `[5, 2, 3, 4]`  

---

## Unresolved Cases (Need Further Testing)

- **V1 EQUAL**: H07 shows inconsistent deltas (e.g., `[1, -1, -1, 0]` vs `[0, +1, 0, 0]`).  
- **V3 EQUAL**: H06 and H12 suggest different deltas (`[+1, 0, 0, 0]` vs `[1, 0, 0, 0]`).  
- **V2 EQUAL**: H02 suggests `[-1, -1, 0, 0]`, but no other evidence.  

---

## Conclusion

This skill provides a deterministic framework for predicting tank levels based on observed rules. For unresolved cases, fallback logic or additional data is required. Always use the original `before` state to determine comparison_case and apply deltas simultaneously to all tanks.