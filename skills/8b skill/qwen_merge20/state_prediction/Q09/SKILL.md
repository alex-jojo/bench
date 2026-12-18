

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q09

### Application Procedure
1. **Identify the color** of the key (K1=Red, K2=Blue, K3=Green).  
2. **Determine the position case** of the two cards of that color:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in 1–3, one in 4–6.  
3. **Apply the rule** for the identified color and position case.  
4. **Check for unresolved cases** (see below) and use default behavior if applicable.  

---

### Supported Rules

#### **K1 (Red)**
- **BOTH_LEFT**:  
  - Move the **right Red card** to position 6 (end of right half).  
    *Example:* Positions [2, 3] → [2, 6].  
- **BOTH_RIGHT**:  
  - Move the **left Red card** to position 3 (left half).  
    *Example:* Positions [4, 6] → [3, 6].  
- **SPLIT**:  
  - Move the **left Red card** to the next position in the right half.  
    *Example:* Positions [2, 5] → [3, 5].  

#### **K2 (Blue)**
- **BOTH_LEFT**:  
  - Move the **right Blue card** to position 6 (end of right half).  
    *Example:* Positions [1, 2] → [1, 6].  
- **BOTH_RIGHT**:  
  - Leave the queue **unchanged**.  
    *Example:* Positions [5, 6] → [5, 6].  
- **SPLIT**:  
  - Move the **left Blue card** to position 5 (right half).  
    *Example:* Positions [1, 6] → [5, 6].  

#### **K3 (Green)**
- **BOTH_LEFT**:  
  - Move the **right Green card** to position 4 (left half).  
    *Example:* Positions [1, 2] → [1, 4].  
- **BOTH_RIGHT**:  
  - Move the **left Green card** to position 2 (left half).  
    *Example:* Positions [4, 6] → [2, 6].  
- **SPLIT**:  
  - Move the **right Green card** to position 3 (left half).  
    *Example:* Positions [2, 5] → [2, 3].  

---

### Unresolved Cases
#### **K1 (Red)**
- **BOTH_LEFT**: Conflicting rules exist (e.g., H01 vs. H13). No consensus on exact movement.  
- **BOTH_RIGHT**: H02 and H13 suggest swapping, but H04 and H10 imply shifting.  

#### **K2 (Blue)**
- **BOTH_LEFT**: H06 and H13 suggest movement to position 6, but H04 and H14 show no effect.  
- **SPLIT**: H05 and H15 report no effect, while H02, H04, and H07 describe movement to position 5.  

#### **K3 (Green)**
- **BOTH_LEFT**: H03 and H09 suggest movement to position 4, but H04 and H10 imply no change.  
- **SPLIT**: H01 and H07 describe swaps, while H05 and H15 report no effect.  

---

### Observations
- **Terminal Reward**: Confirmed in H02, H06, H12, and H13 (reward=1) or H05, H10, H15 (reward=0).  
- **Consistency**: Rules for **BOTH_LEFT** (K1), **BOTH_RIGHT** (K2), and **SPLIT** (K3) are most consistently supported.  
- **Unchanging Queues**: Pressing a key with no effect still costs an action (e.g., K2 in BOTH_RIGHT).  

---

### Notes
- **Rule Precedence**: Rules apply consistently for the same key and case.  
- **Generalization**: Rules for **BOTH_LEFT** and **BOTH_RIGHT** are prioritized over **SPLIT** cases where evidence is conflicting.  
- **Exceptions**: Unresolved cases may require further testing or context-specific adjustments.  

``` 

This skill synthesizes the most consistent rules from the sources while clearly documenting unresolved cases and their evidence. It prioritizes rules with broad support and highlights exceptions where conflicting or incomplete information exists.