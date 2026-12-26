

### Skill: Key Rearrangement Rules for Q07

**Rules for K1 (inspects B):**
- **BOTH_LEFT**: Swap positions 1 ↔ 4 and 3 ↔ 5.  
  *Example*: H01: B cards at [1,3] → after K1, positions 1 and 4 are swapped, positions 3 and 5 are swapped.  
- **SPLIT**: Move left B to position 2 and right B to position 5.  
  *Example*: H03: B cards at [3,6] → after K1, B at position 2 and 5.  
- **BOTH_RIGHT**: Swap positions 4 ↔ 5.  
  *Example*: H17: B cards at [5,6] → after K1, positions 4 and 5 are swapped.

**Rules for K2 (inspects R):**
- **SPLIT**: Swap positions 1 ↔ 5, and move left R to position 3, right R to position 5.  
  *Example*: H02: R cards at [2,4] → after K2, R at [3,5], positions 1 and 5 swapped.  
- **BOTH_LEFT**: Swap positions 2 ↔ 5 and 3 ↔ 4.  
  *Example*: H05: R cards at [1,4] → after K2, positions 2 and 5 swapped, positions 3 and 4 swapped.  
- **BOTH_RIGHT**: Swap positions 4 ↔ 5.  
  *Example*: H04: R cards at [5,6] → after K2, positions 4 and 5 swapped.

**Rules for K3 (inspects G):**
- **BOTH_LEFT**: Move both G cards to front (positions 1,2), and swap positions 5 ↔ 6.  
  *Example*: H05: G cards at [2,3] → after K3, G at [1,2], positions 5 and 6 swapped.  
- **SPLIT**: Swap right G with position 6 and left G with position 3.  
  *Example*: H09: G cards at [2,4] → after K3, G at [2,4], positions 3 and 6 swapped.  
- **BOTH_RIGHT**: Swap positions 4 ↔ 5.  
  *Example*: H04: G cards at [2,6] → after K3, positions 4 and 5 swapped.

**Unresolved Cases**:  
- K2's **BOTH_LEFT** and **BOTH_RIGHT** rules may have edge cases (e.g., H04, H05).  
- K3's **SPLIT** behavior (e.g., H14) shows inconsistent card movements, suggesting possible exceptions.  

**Citations**:  
- H01, H02, H03, H04, H05, H09, H14, H17.