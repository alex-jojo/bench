

# Valve Delta Rules for Tank Level Predictions (TK05)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B, B-C, C-D).
2. **Compare the left tank level to the right tank level** in the `before` state:
   - **HIGH**: Left > Right
   - **EQUAL**: Left = Right
   - **LOW**: Left < Right
3. **Retrieve the delta vector** for the valve and comparison case from the rule table below.
4. **Apply the delta to all four tanks** simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`
5. **Clamp negative values to zero** if any tank level drops below zero.

---

## Conditional Rules

### **Valve V1 (A & B)**  
- **HIGH (A > B)**: Δ = **[-1, +1, 0, +1]**  
  *Example:* [5,2,2,10] → [4,3,2,11] (A↓1, B↑1, D↑1)  
- **EQUAL (A = B)**: Δ = **[-1, 0, 0, 0]**  
  *Example:* [4,4,5,9] → [3,4,5,9] (A↓1)  
- **LOW (A < B)**: Δ = **[-1, 0, +1, 0]**  
  *Example:* [3,4,5,9] → [2,4,6,9] (A↓1, C↑1)  

### **Valve V2 (B & C)**  
- **HIGH (B > C)**: Δ = **[0, 0, +1, 0]**  
  *Example:* [8,8,7,2] → [8,8,8,2] (C↑1)  
- **EQUAL (B = C)**: Δ = **[-1, 0, +1, -1]**  
  *Example:* [8,8,8,2] → [7,8,9,1] (A↓1, C↑1, D↓1)  
- **LOW (B < C)**: Δ = **[+1, 0, +1, 0]**  
  *Example:* [4,6,8,11] → [5,6,9,11] (A↑1, C↑1)  

### **Valve V3 (C & D)**  
- **HIGH (C > D)**: Δ = **[0, -1, 0, -1]**  
  *Example:* [5,6,10,0] → [5,5,10,0] (B↓1, D↓1)  
- **EQUAL (C = D)**: Δ = **[0, 0, 0, +1]**  
  *Example:* [9,8,9,9] → [9,8,9,10] (D↑1)  
- **LOW (C < D)**: Δ = **[0, -1, +1, +1]**  
  *Example:* [4,2,3,12] → [4,1,4,13] (B↓1, C↑1, D↑1)  

---

## Unresolved Cases

### **Valve V1**  
- **EQUAL (A = B)**: Confirmed by H01 and H03.  
- **LOW (A < B)**: Confirmed by H01, H03, H05, and H13.  
- **HIGH (A > B)**: Confirmed by H01 and H05 (delta includes D↑1).  

### **Valve V2**  
- **HIGH (B > C)**: Confirmed by H02, H04, and H06.  
- **EQUAL (B = C)**: Confirmed by H02, H04, and H06.  
- **LOW (B < C)**: Confirmed by H02, H03, and H06.  

### **Valve V3**  
- **HIGH (C > D)**: Confirmed by H06, H13, and H20.  
- **EQUAL (C = D)**: Confirmed by H02, H06, and H20.  
- **LOW (C < D)**: Confirmed by H01, H02, H03, H06, H13, H17, H19.  

---

## Key Notes

- **Delta vectors apply to all four tanks** simultaneously, regardless of valve connectivity.  
- **Clamping to zero** ensures tank levels never drop below zero.  
- **Conflicting rules** (e.g., V1 HIGH delta for D) are resolved by matching examples (H01 vs H05).  
- **Unresolved cases** (e.g., V2 HIGH, V3 EQUAL) lack empirical evidence and require further testing.  

This skill synthesizes all observed rules and highlights unresolved cases, ensuring accurate predictions for tested scenarios while acknowledging limitations for untested ones.