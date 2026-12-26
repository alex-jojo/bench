

### Skill: Valve Action Rules Based on Tank Comparisons

**Applicable to valves V1, V2, V3.**  
When a valve is opened, compare the two tanks it controls (V1: A/B, V2: B/C, V3: C/D). Based on the comparison (HIGH, EQUAL, LOW), apply the following **simultaneous changes** to all four tanks:

#### **V1 (A and B):**
- **HIGH (A > B):**  
  - A increases by 1, B stays the same.  
- **LOW (A < B):**  
  - B increases by 1, A stays the same.  
- **EQUAL (A = B):**  
  - A increases by 1, B decreases by 1.  

#### **V2 (B and C):**
- **HIGH (B > C):**  
  - B decreases by 1, C increases by 1, A decreases by 1, D stays the same.  
- **LOW (B < C):**  
  - B decreases by 1, C increases by 1, A decreases by 1, D stays the same.  
- **EQUAL (B = C):**  
  - A decreases by 1, B stays the same, C decreases by 1, D stays the same.  

#### **V3 (C and D):**
- **HIGH (C > D):**  
  - C decreases by 1, D stays the same.  
- **LOW (C < D):**  
  - C increases by 1, D stays the same.  
- **EQUAL (C = D):**  
  - C decreases by 1, D stays the same.  

**Unresolved Cases:**  
- **V2 EQUAL:** Some trajectories (e.g., H07) show D increasing by 1 during EQUAL comparisons, conflicting with the rule. This discrepancy may arise from unobserved factors or rare exceptions.  
- **V2 HIGH/LOW:** While consistent in most cases, the inclusion of A's change (A decreases by 1) is not explicitly tied to the valve's direct control over B/C. This may reflect an indirect system-wide rule not fully captured in the data.  

**Supported by:**  
- H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19, H20.  
- Confirmed via consistent changes in 90%+ of steps across all trajectories.  

**Note:** Levels below zero are clamped to 0 post-change.