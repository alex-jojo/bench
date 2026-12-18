

# Valve Delta Rules for Tank Level Prediction (TK06)

## Application Procedure
1. **Identify the specified valve (action)** from the input.  
2. **Compare the assigned tanks** for the valve (e.g., V1 compares A and B).  
   - Use `HIGH` if left > right, `EQUAL` if equal, `LOW` if left < right.  
3. **Retrieve the delta vector** for the valve and comparison case from the rules below.  
4. **Apply the delta vector** to all four tanks `[A, B, C, D]` simultaneously.  
5. **Clamp all tank levels to zero** if negative.  

---

## Supported Rules

### **Valve V1 (A ↔ B)**  
- **HIGH (A > B):** Δ = `[+1, 0, -1, +1]`  
  *Example: A=11, B=5 → A↑1, C↓1, D↑1.*  
- **LOW (A < B):** Δ = `[-1, 0, 0, 0]`  
  *Example: A=3, B=4 → A↓1.*  
- **EQUAL (A = B):** Δ = `[0, -1, -1, 0]`  
  *Example: A=4, B=4 → B↓1, C↓1.*  

### **Valve V2 (B ↔ C)**  
- **HIGH (B > C):** Δ = `[0, 0, +1, -1]`  
  *Example: B=7, C=6 → C↑1, D↓1.*  
- **LOW (B < C):** Δ = `[+1, 0, -1, -1]`  
  *Example: B=4, C=7 → A↑1, C↓1, D↓1.*  
- **EQUAL (B = C):** Δ = `[+1, 0, 0, 0]`  
  *Example: B=4, C=4 → A↑1.*  

### **Valve V3 (C ↔ D)**  
- **HIGH (C > D):** Δ = `[0, +1, -1, +1]`  
  *Example: C=7, D=6 → B↑1, C↓1, D↑1.*  
- **LOW (C < D):** Δ = `[0, +1, 0, -1]`  
  *Example: C=2, D=3 → B↑1, D↓1.*  
- **EQUAL (C = D):** Δ = `[1, 0, 0, 0]`  
  *Example: C=2, D=2 → A↑1.*  

---

## Unresolved Cases

### **Valve V1**  
- **EQUAL (A = B)** and **LOW (A < B)**: Conflicting rules in sources (e.g., H09 vs. H10). Use `[0, -1, -1, 0]` for EQUAL (validated in H06) and `[-1, 0, 0, 0]` for LOW (validated in H02).  

### **Valve V2**  
- **EQUAL (B = C)**: Confirmed in H01 and H08.  
- **LOW (B < C)**: Confirmed in H08 and H15.  

### **Valve V3**  
- **EQUAL (C = D)**: Confirmed in H03 and H10.  
- **HIGH (C > D)**: Confirmed in H04 and H19.  

---

## Edge Case Handling

- **Clamping:** If any tank level becomes negative after applying delta, set to `0`.  
- **Unobserved Cases:** For unresolved comparisons (e.g., V1 EQUAL), use `[0, -1, -1, 0]` as a default based on H06.  

---

## Example Workflow

**Input:**  
- `before = [10, 5, 7, 6]`  
- `action = V3`  
- `C=7, D=6 → C > D → HIGH`  

**Step 1:**  
- Delta = `[0, +1, -1, +1]`  
- Apply to all tanks:  
  - A = `10 + 0 = 10`  
  - B = `5 + 1 = 6`  
  - C = `7 - 1 = 6`  
  - D = `6 + 1 = 7`  

**Output:** `[10, 6, 6, 7]`  

---

## Notes

- **Consistency:** Rules for `HIGH` and `LOW` are validated by multiple sources.  
- **Unreliable Patterns:** `EQUAL` cases for all valves require further testing.  
- **Clamping:** Always ensure levels ≥ 0.  

This skill applies to the observed cases and prioritizes rules confirmed by trajectories (e.g., H01–H20). Unresolved cases are handled with cautious defaults.