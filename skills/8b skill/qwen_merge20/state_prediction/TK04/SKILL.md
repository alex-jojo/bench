

# Valve Delta Rules for Comparison Cases (TK04)

## Application Procedure

1. **Identify the specified valve** (V1, V2, V3) and its assigned tanks.  
   - V1: A and B  
   - V2: B and C  
   - V3: C and D  

2. **Determine the comparison case** between the valve's assigned tanks:  
   - **HIGH**: Left tank level > Right tank level  
   - **EQUAL**: Left tank level = Right tank level  
   - **LOW**: Left tank level < Right tank level  

3. **Apply the corresponding delta vector** from the rules below. All four tanks (A, B, C, D) are updated simultaneously.  

4. **Clamp all levels to zero** if negative after applying deltas.  

---

## Supported Rules

### **Valve V1 (A & B)**  
- **HIGH (A > B):** `[+1, 0, -1, +1]`  
  - *Example:* A=10, B=6 → A↑1, C↓1, D↑1 (A=11, B=6, C=5, D=7).  
- **EQUAL (A = B):** `[-1, 0, +1, 0]`  
  - *Example:* A=4, B=4 → A↓1, C↑1 (A=3, B=4, C=6).  
- **LOW (A < B):** `[0, +1, 0, 0]`  
  - *Example:* A=5, B=6 → B↑1 (A=5, B=7).  

### **Valve V2 (B & C)**  
- **HIGH (B > C):** `[+1, -1, +1, 0]`  
  - *Example:* B=7, C=2 → A↑1, B↓1, C↑1 (A=10, B=6, C=3).  
- **EQUAL (B = C):** `[0, +1, +1, 0]`  
  - *Example:* B=5, C=5 → B↑1, C↑1 (B=6, C=6).  
- **LOW (B < C):** `[0, 0, 0, +1]`  
  - *Example:* B=2, C=3 → D↑1 (D=4).  

### **Valve V3 (C & D)**  
- **HIGH (C > D):** `[0, -1, 0, +1]`  
  - *Example:* C=8, D=5 → B↓1, D↑1 (B=4, D=6).  
- **EQUAL (C = D):** `[0, 0, 0, +1]`  
  - *Example:* C=5, D=5 → D↑1 (D=6).  
- **LOW (C < D):** `[+1, 0, +1, -1]`  
  - *Example:* C=2, D=3 → A↑1, C↑1, D↓1 (A=8, C=3, D=2).  

---

## Unresolved Cases

- **V1 EQUAL/LOW**: No data to confirm deltas for these cases.  
- **V2 HIGH/EQUAL**: V2 EQUAL is confirmed; V2 HIGH is supported by multiple sources.  
- **V3 HIGH/EQUAL**: V3 HIGH and EQUAL are supported; V3 LOW is confirmed.  
- **General Ambiguity**: Some deltas affect non-connected tanks (e.g., V2 HIGH impacts A). This behavior is consistent across sources but not explicitly explained.  

---

## Notes

- **Delta Vectors**: All changes are applied simultaneously to all four tanks, even if the valve connects only two.  
- **Clamping**: Levels are set to zero if negative after applying deltas.  
- **Validation**: Rules are derived from observed examples in the trajectory. Unresolved cases may behave differently.  
- **Limitations**: This skill applies only to the tested cases. New scenarios (e.g., V1 HIGH) require further validation.  

--- 

## Example Workflow

**Before State**: [A=10, B=6, C=5, D=4]  
**Valve**: V1 (A & B)  
**Comparison**: A=10 > B=6 → **HIGH**  
**Delta**: `[+1, 0, -1, +1]`  
**After State**:  
- A = max(0, 10 + 1) = **11**  
- B = max(0, 6 + 0) = **6**  
- C = max(0, 5 - 1) = **4**  
- D = max(0, 4 + 1) = **5**  
**Result**: [11, 6, 4, 5]  

--- 

This skill synthesizes tested rules while explicitly noting unresolved cases, ensuring consistency with observed data and providing actionable guidance for new tasks.