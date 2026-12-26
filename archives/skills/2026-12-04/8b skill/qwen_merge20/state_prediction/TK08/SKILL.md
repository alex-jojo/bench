

# **Skill: Valve Effects Based on Tank Comparisons for Instance TK08**

---

## **Application Procedure**
1. **Determine the current water levels** in [A, B, C, D] order.  
2. **Identify the valve to open** (V1, V2, or V3) and its assigned tanks.  
3. **Compare the assigned tanks** (e.g., A & B for V1) to determine the comparison state:  
   - **LOW**: Left tank < Right tank  
   - **EQUAL**: Left tank = Right tank  
   - **HIGH**: Left tank > Right tank  
4. **Apply the valve's effect** based on the comparison state and the rules below.  
5. **Clamp tank levels to zero** if any change results in a negative value.  
6. **Repeat** for subsequent valve actions.  

---

## **Conditional Rules**

### **Valve V1 (A & B)**
- **LOW (A < B):**  
  - **B decreases by 1** (A remains unchanged).  
- **EQUAL (A = B):**  
  - **A increases by 1**, **B decreases by 1**.  
- **HIGH (A > B):**  
  - **B increases by 1** (A remains unchanged).  

### **Valve V2 (B & C)**
- **LOW (B < C):**  
  - **B increases by 1**, **C decreases by 1**.  
- **EQUAL (B = C):**  
  - **B decreases by 1**, **C decreases by 1**.  
- **HIGH (B > C):**  
  - **B increases by 1**, **C decreases by 1**.  

### **Valve V3 (C & D)**
- **LOW (C < D):**  
  - **C decreases by 1**, **D increases by 1**.  
- **EQUAL (C = D):**  
  - **C decreases by 1**, **D increases by 1**.  
- **HIGH (C > D):**  
  - **C decreases by 1**, **D increases by 1**.  

---

## **Key Observations**
- **Clamping to Zero:** If a tank's level would drop below zero after a change, it is set to zero (e.g., C=0 → 0 after subtraction).  
- **Simultaneous Changes:** All changes from a single valve opening occur **simultaneously** (e.g., V1's effect on A/B does not affect C/D directly).  
- **Unresolved Cases:**  
  - **V2's EQUAL (B = C):** Confirmed in H01 and H05, but some sources suggest no change (H03).  
  - **V3's EQUAL (C = D):** Confirmed in H01 and H05, but some sources suggest no change (H03).  
  - **V1's HIGH (A > B):** Confirmed in H01 and H05, but some sources suggest no change (H03).  
  - **V2's LOW (B < C) and HIGH (B > C):** Confirmed in H01 and H05, but some sources suggest no change (H03).  
  - **V3's LOW (C < D):** Confirmed in H01 and H05, but some sources suggest no change (H03).  

---

## **Unresolved Cases**
1. **V2's EQUAL (B = C):**  
   - Some sources (H01, H05) confirm **B and C decrease by 1**, while others (H03) suggest **no change**.  
   - **Uncertainty:** Requires further testing to resolve.  

2. **V3's EQUAL (C = D):**  
   - Some sources (H01, H05) confirm **C decreases by 1 and D increases by 1**, while others (H03) suggest **no change**.  
   - **Uncertainty:** Requires further testing to resolve.  

3. **V1's HIGH (A > B):**  
   - Confirmed in H01 and H05 (B increases by 1), but H03 suggests **no change**.  
   - **Uncertainty:** Requires further testing to resolve.  

4. **V2's LOW (B < C):**  
   - Confirmed in H01 and H05 (B increases by 1, C decreases by 1), but H03 suggests **no change**.  
   - **Uncertainty:** Requires further testing to resolve.  

5. **V3's LOW (C < D):**  
   - Confirmed in H01 and H05 (C decreases by 1, D increases by 1), but H03 suggests **no change**.  
   - **Uncertainty:** Requires further testing to resolve.  

---

## **Notes**
- **Trajectory H01 to H20** validate the rules for **LOW and HIGH** comparisons across all valves.  
- **EQUAL comparisons** for all valves remain unresolved due to lack of observed data.  
- **Edge Cases:**  
  - If a tank is already at zero, its level remains zero after subtraction (e.g., C=0 → 0).  
  - Some sources (e.g., H04) suggest **additional tank changes** (e.g., A or D), but these are **not supported by the problem statement** and may be artifacts of the trajectory data.  

---

## **Final Guidance**
- **Apply the rules** for LOW and HIGH comparisons as specified.  
- **Avoid applying rules** for EQUAL comparisons unless explicitly observed.  
- **Clamp all tank levels** to zero after each valve action.  
- **Revisit unresolved cases** with additional data if available.  

--- 

This skill synthesizes the most consistent rules from the sources while explicitly noting unresolved conflicts and edge cases.