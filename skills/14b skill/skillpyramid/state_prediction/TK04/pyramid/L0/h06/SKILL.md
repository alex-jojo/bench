---
name: state-prediction-tk04-h06
description: |
  Skill: Valve Action and Comparison Case Effects
---

### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H06:**

1. **V2 (B-C valve) in LOW (B < C):**  
   - **Change vector:** `[0, 0, 0, +1]`  
   - **Effect:** Increases **D** by 1.  
   - **Evidence:** Steps 1, 3, 4 (B < C, D increases by 1).

2. **V3 (C-D valve) in HIGH (C > D):**  
   - **Change vector:** `[0, -1, 0, +1]`  
   - **Effect:** Decreases **B** by 1, increases **D** by 1.  
   - **Evidence:** Step 2 (C=9 > D=7, B drops to 4, D rises to 8).

3. **V1 (A-B valve) in HIGH (A > B):**  
   - **Change vector:** `[+1, 0, -1, +1]`  
   - **Effect:** Increases **A** by 1, decreases **C** by 1, increases **D** by 1.  
   - **Evidence:** Step 5 (A=6 > B=4, A→7, C→8, D→11).

**Unresolved Cases:**  
- No data exists for other comparison cases (EQUAL, HIGH) for V1, V2, or V3.  
- No evidence for V2 in EQUAL (B=C) or HIGH (B > C) cases.  

**Application Guidance:**  
- Use observed vectors for **V2 (LOW)**, **V3 (HIGH)**, and **V1 (HIGH)**.  
- Avoid assuming rules for untested cases (e.g., V2 in HIGH, V1 in LOW).  

**Trajectory ID:** H06  
**Key Observations:**  
- D consistently increases in all steps, often tied to valve actions.  
- B decreases only when V3 is opened in HIGH (C > D).  
- C decreases only when V1 is opened in HIGH (A > B).
