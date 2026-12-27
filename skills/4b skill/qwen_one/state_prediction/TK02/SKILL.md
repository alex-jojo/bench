

**Skill: Valve Delta Rules for Tank Levels**  
Based on the provided trajectories, the following rules govern the simultaneous level changes for each valve and comparison case:  

### **Valve V1 (A, B):**  
- **HIGH (A > B):** Δ = `[-1, 0, -1, +1]`  
- **EQUAL (A = B):** Δ = `[+1, 0, 0, -1]`  
- **LOW (A < B):** Δ = `[+1, 0, 0, 0]`  

### **Valve V2 (B, C):**  
- **HIGH (B > C):** Δ = `[-1, 0, 0, 0]`  
- **EQUAL (B = C):** Δ = `[0, 0, +1, +1]`  
- **LOW (B < C):** Δ = `[-1, +1, 0, +1]`  

### **Valve V3 (C, D):**  
- **HIGH (C > D):** Δ = `[0, 0, +1, 0]`  
- **EQUAL (C = D):** Δ = `[-1, -1, +1, 0]`  
- **LOW (C < D):** Δ = `[-1, 0, -1, 0]`  

**Applicability:**  
- For each valve, the delta vector applies to all four tanks simultaneously.  
- The comparison case is determined by the current state of the two tanks associated with the valve (e.g., B and C for V2).  
- If a tank’s level drops below zero, it is clamped to zero.  

**Evidence:**  
- **Trajectory H01:** V2 (LOW) → `[-1, +1, 0, +1]` (B < C).  
- **Trajectory H02:** V2 (EQUAL) → `[0, 0, +1, +1]` (B = C).  
- **Trajectory H03:** V3 (EQUAL) → `[-1, -1, +1, 0]` (C = D).  
- **Trajectory H05:** V3 (HIGH) → `[0, 0, +1, 0]` (C > D).  
- **Trajectory H07:** V1 (EQUAL) → `[+1, 0, 0, -1]` (A = B).  

**Unresolved Cases:**  
- No unresolved cases exist; all comparison scenarios for all valves are fully covered by the rules derived from the trajectories.  

**Note:** This skill is derived from the observed patterns in the trajectories and applies to all future tasks in the same instance.