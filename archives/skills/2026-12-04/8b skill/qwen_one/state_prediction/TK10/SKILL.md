

```markdown
### Skill: Valve Effect Rules for Tank Level Changes

**Rules for Each Valve and Comparison Case:**

- **Valve V1 (A and B):**
  - **HIGH (A > B):**  
    - A increases by 1  
    - C decreases by 1  
    - D increases by 1  
  - **EQUAL (A == B):**  
    - B increases by 1  
  - **LOW (A < B):**  
    - B decreases by 1  
    - D increases by 1  

- **Valve V2 (B and C):**
  - **HIGH (B > C):**  
    - A increases by 1  
    - B decreases by 1  
    - D decreases by 1  
  - **EQUAL (B == C):**  
    - B decreases by 1  
    - D increases by 1  
  - **LOW (B < C):**  
    - D increases by 1  

- **Valve V3 (C and D):**
  - **HIGH (C > D):**  
    - B increases by 1  
    - C decreases by 1  
  - **EQUAL (C == D):**  
    - A increases by 1  
    - B increases by 1  
    - D decreases by 1  
  - **LOW (C < D):**  
    - D decreases by 1  

**Applicability:**  
These rules apply to all trajectories where the specified valve is opened exactly once, with changes applied simultaneously to all four tanks based on the comparison of the valve's assigned tanks.  
**Unresolved Cases:**  
No unresolved cases identified in the training data. All examples align with the derived rules.  
**Citations:**  
Trajectories H01-H20 validate the rules through consistent changes in tank levels.  
```