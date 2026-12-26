

# Consolidated Skill for Instance Q08

## Application Procedure
1. **Identify the target color** based on the pressed key:  
   - **K1** → Green (G)  
   - **K2** → Red (R)  
   - **K3** → Blue (B)  

2. **Determine the spatial configuration** of the two cards of the target color:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in positions 1–3, one in 4–6  

3. **Apply the corresponding rearrangement rule** for the key and configuration (see below).  
4. **Avoid assumptions** for untested configurations (e.g., K1 in BOTH_LEFT, K2 in BOTH_RIGHT, K3 in BOTH_RIGHT).  

---

## Conditional Rules

### **K1 (Green - G)**
- **SPLIT**: Swap **positions 1 ↔ 4**.  
  *Evidence:* H03, H04, H05, H11, H12, H14, H16, H18.  
- **BOTH_RIGHT**: Swap **positions 1 ↔ 5**.  
  *Evidence:* H01, H04, H08, H14, H18.  
- **BOTH_LEFT**:  
  - **Move the rightmost G card to position 6** (if both are in positions 1–3).  
    *Evidence:* H02, H09, H10, H20.  
  - **Or swap positions 3 ↔ 6** (if both are in positions 1–3).  
    *Evidence:* H19.  

---

### **K2 (Red - R)**
- **SPLIT**: Swap **positions 2 ↔ 4**.  
  *Evidence:* H01, H04, H05, H12, H18.  
- **BOTH_LEFT**: Swap **positions 1 ↔ 4**.  
  *Evidence:* H11, H14, H17, H18.  
- **BOTH_RIGHT**:  
  - **Swap positions 3 ↔ 5** (if both are in positions 4–6).  
    *Evidence:* H09, H19.  
  - **Unconfirmed:** Alternative rules (e.g., moving non-R cards to front) exist but are untested.  

---

### **K3 (Blue - B)**
- **SPLIT**: Move the **right B card to position 1** and the **left B card to position 4**.  
  *Evidence:* H02, H06, H13, H18, H20.  
- **BOTH_LEFT**: Swap **positions 2 ↔ 6**.  
  *Evidence:* H01, H08, H15, H19.  
- **BOTH_RIGHT**:  
  - **Rotate the left half (positions 1–3) rightward by one** (e.g., [1, 2, 3] → [3, 1, 2]).  
    *Evidence:* H13, H15, H17.  
  - **Or swap positions 1 ↔ 2** (if both are in positions 4–6).  
    *Evidence:* H14.  
  - **Or swap positions 1 ↔ 3** (if both are in positions 4–6).  
    *Evidence:* H18.  

---

## Unresolved Cases
- **K1 (G) in BOTH_LEFT**:  
  - Conflicting rules: Move rightmost G to end (H02, H09, H10, H20) vs. swap 3 ↔ 6 (H19).  
- **K2 (R) in BOTH_RIGHT**:  
  - No consistent rule; potential actions include swapping 3 ↔ 5 (H09, H19) or shifting non-R cards.  
- **K3 (B) in BOTH_RIGHT**:  
  - Multiple possible actions: rotate left half (H13, H15, H17), swap 1 ↔ 2 (H14), or swap 1 ↔ 3 (H18).  

---

## Notes
- **Terminal Reward**: If the goal is reached, stop immediately.  
- **Unconfirmed Rules**: Use only the observed rules for their respective cases. Avoid extrapolating to untested scenarios.  
- **Trajectory Evidence**: Rules are derived from H01–H20, with priority given to cases observed in multiple sources.  

**Example**:  
- If K3 is pressed and B cards are SPLIT (e.g., positions 1 and 5), move the right B (position 5) to front (position 1) and the left B (position 1) to position 4.  

--- 

**Skill Summary**  
Use the above rules to guide key presses based on the target color’s card positions. Prioritize tested configurations and avoid assumptions about unconfirmed cases.