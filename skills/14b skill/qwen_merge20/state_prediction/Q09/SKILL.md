

# **Instance Q09: Key Press Rearrangement Skill**

---

## **Application Procedure**

1. **Identify the Inspection Color and Branch**  
   - For each key press (K1, K2, K3), determine the **branch** (SPLIT, BOTH_LEFT, BOTH_RIGHT) based on the positions of the two cards of the inspected color:
     - **SPLIT**: One card in positions 1–3, one in 4–6.
     - **BOTH_LEFT**: Both cards in positions 1–3.
     - **BOTH_RIGHT**: Both cards in positions 4–6.

2. **Apply the Corresponding Rule**  
   - Use the rules below for the observed branch and key. If a branch is untested, avoid assumptions and test via additional steps.

3. **Record the New Queue State**  
   - Use the source positions listed in the rule to construct the next state. The queue retains the same six cards but in a new order.

---

## **Supported Rules**

### **K1 (Red)**
- **BOTH_LEFT**: Swap positions **3 and 6**.  
  *Evidence*: H01, H02, H10, H12, H15, H18.  
- **BOTH_RIGHT**:  
  - **Rotate first three positions left by one** (1→2→3→1) and **swap positions 4 and 5**.  
    *Evidence*: H19.  
  - **Move Red cards from positions 4 and 6 to 3 and 5**.  
    *Evidence*: H16.  
- **SPLIT**:  
  - **Swap positions 1 and 4**.  
    *Evidence*: H20.  
  - **Move left Red (positions 1–3) to position 3**.  
    *Evidence*: H16.  
  - **Rotate first three positions left (1→2→3→1)** and move left Red to position 4.  
    *Evidence*: H18.  
  - **Swap positions 3 and 4** (left Red to 3, right Red to 1).  
    *Evidence*: H01.  

### **K2 (Blue)**
- **BOTH_LEFT**:  
  - **Move second Blue (position 2 or 3) to position 6**.  
    *Evidence*: H02, H12, H15, H16.  
  - **Rotate left half right by one** (1→2→3→1) and **right half left by one** (4→5→6→4).  
    *Evidence*: H08.  
- **BOTH_RIGHT**:  
  - **Rotate first three positions left by one** (1→2→3→1).  
    *Evidence*: H08, H19.  
  - **Swap positions 1 and 2**.  
    *Evidence*: H16.  
- **SPLIT**:  
  - **Swap positions 1 and 5**.  
    *Evidence*: H07, H11, H12, H17, H20.  
  - **Move left Blue (positions 1–3) to position 5**.  
    *Evidence*: H04, H09.  

### **K3 (Green)**
- **BOTH_LEFT**:  
  - **Move second Green (position 3) to position 4**.  
    *Evidence*: H12, H15, H16.  
  - **Move first non-Green to position 6**.  
    *Evidence*: H08.  
- **BOTH_RIGHT**:  
  - **Swap positions 2 and 4**.  
    *Evidence*: H01, H04, H10, H13.  
  - **Move first Green (position 4) to position 2**.  
    *Evidence*: H14.  
- **SPLIT**:  
  - **Swap positions 3 and 4** (left Green to 4, right Green to 6).  
    *Evidence*: H01, H11.  
  - **Swap positions 3 and 4 and 5 and 6**.  
    *Evidence*: H07.  
  - **Move right Green (positions 4–6) to position 3**.  
    *Evidence*: H14, H17.  

---

## **Unresolved Cases**

### **K1 (Red)**
- **BOTH_LEFT**: Conflicting rules (swap 3↔6 vs. rotate left half).  
- **SPLIT**: Inconsistent behavior (e.g., swap 1↔4 vs. rotate left half).  
- **BOTH_RIGHT**: No consistent rule (e.g., H16 vs. H19).  

### **K2 (Blue)**
- **BOTH_LEFT**: Inconsistent outcomes (e.g., H16 vs. H17).  
- **BOTH_RIGHT**: Unclear behavior (e.g., H16 vs. H19).  
- **SPLIT**: Some sources suggest swapping positions 1↔5, others moving left Blue to position 5.  

### **K3 (Green)**
- **BOTH_LEFT**: Unclear if the rule applies to both cards being in positions 1–3.  
- **BOTH_RIGHT**: Unclear if the rule applies to both cards being in positions 4–6.  
- **SPLIT**: Inconsistent behavior (e.g., H07 vs. H11).  

---

## **Applicability**

- Use the above rules **only when the branch (SPLIT/BOTH_LEFT/BOTH_RIGHT) matches the observed positions of the inspected color**.  
- **Avoid assuming rules for untested branches** (e.g., K1 in BOTH_RIGHT, K2 in BOTH_LEFT, K3 in BOTH_LEFT).  
- If a key press results in an unchanged queue, it still costs one action.  
- Prioritize **tested cases** (e.g., K2 SPLIT, K3 SPLIT, K1 BOTH_LEFT) and **avoid unverified rules**.  

---

## **Trajectory Evidence**

- **H01–H20** confirm the rules listed above.  
- **Conflicts** arise when the same key/branch yields different outcomes in different trajectories (e.g., K1 SPLIT, K2 BOTH_LEFT).  
- **Unresolved cases** require further testing to confirm or refine the rules.  

--- 

**Note:** This skill is a synthesis of 20 independently written rules. Apply it with caution in untested scenarios.