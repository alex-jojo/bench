

# **Skill for Instance Q04: Card Rearrangement Based on Key and Color Position**

---

## **Application Procedure**

1. **Pre-Press Analysis:**
   - Identify the **two cards** of the **inspected color** (R, G, or B) in the queue.
   - Determine their **relative positions**:
     - **BOTH_LEFT**: Both cards in positions 1–3.
     - **BOTH_RIGHT**: Both cards in positions 4–6.
     - **SPLIT**: One card in left half (1–3), one in right half (4–6).

2. **Action Selection:**
   - Apply the **confirmed rules** below based on the inspected key and card configuration.
   - **Avoid assumptions** for untested configurations (e.g., SPLIT for K1, BOTH_LEFT for K2).

3. **Execute the Action:**
   - Follow the specific rearrangement rules for the key and configuration.
   - If the configuration is **unresolved**, skip the action or defer to further testing.

---

## **Conditional Rules**

### **K1 (Red Inspection)**
- **BOTH_LEFT** (both R cards in positions 1–3):  
  - **Rotate the right half (positions 4–6) left by one** (e.g., `[A, B, C]` → `[B, C, A]`).  
  - *Evidence:* H03, H06, H14.
- **BOTH_RIGHT** (both R cards in positions 4–6):  
  - **Swap positions 1 and 6** (e.g., `X` at position 1 ↔ `Y` at position 6).  
  - *Evidence:* H07, H15.
- **SPLIT** (one R in left, one in right):  
  - **Move the right R card to position 3** (left half).  
  - *Evidence:* H04, H09.
  - *Unconfirmed:* Some sources suggest moving R to position 4 or 6 (H19).

---

### **K2 (Green Inspection)**
- **BOTH_LEFT** (both G cards in positions 1–3):  
  - **Swap positions 2 and 4** (e.g., `X` at position 2 ↔ `Y` at position 4).  
  - *Evidence:* H07, H19.
- **BOTH_RIGHT** (both G cards in positions 4–6):  
  - **Move the first G to position 1**, second G to position 5.  
  - *Evidence:* H01, H13.
- **SPLIT** (one G in left, one in right):  
  - **Move the right G to position 3** (left half), swapping with the card at position 3.  
  - *Evidence:* H02, H04, H16.
  - *Alternative:* Some sources suggest moving right G to position 5 (H09) or swapping positions 3 and 4 (H15).

---

### **K3 (Blue Inspection)**
- **BOTH_LEFT** (both B cards in positions 1–3):  
  - **Swap positions 1 and 2** (e.g., `X` at position 1 ↔ `Y` at position 2).  
  - *Evidence:* H07, H20.
- **BOTH_RIGHT** (both B cards in positions 4–6):  
  - **Swap positions 3 and 4**, and positions 5 and 6.  
  - *Evidence:* H20.
- **SPLIT** (one B in left, one in right):  
  - **Move the right B to position 4** (adjacent to the left B).  
  - *Evidence:* H04, H09.
  - *Alternative:* Some sources suggest swapping with position 6 (H02) or no effect (H10).

---

## **Unresolved Cases**

### **K1 (Red)**
- **SPLIT** (e.g., R cards in positions 1 and 5):  
  - No consistent rule. Some sources suggest swapping R cards (H17), others show no change (H10).
- **BOTH_LEFT** (conflicting rules):  
  - H03 suggests rotating the right half, while H19 suggests swapping position 4 with 6.

### **K2 (Green)**
- **BOTH_RIGHT**: No evidence for this configuration (H01, H13 only test split or left-half cases).
- **SPLIT**: Conflicting effects (e.g., moving to position 3 vs. 5; H09 vs. H15).

### **K3 (Blue)**
- **BOTH_RIGHT**: H20 describes swapping positions 3–6, but H02 suggests a different behavior.
- **SPLIT**: Some trajectories show no effect (H10), while others move the right B to position 4 (H04).

---

## **Notes**
- **Terminal Reward:** Confirmed rules (e.g., H13) can achieve the goal if applied sequentially.
- **Unconfirmed Rules:** Use only for tested configurations. Avoid assumptions for untested cases (e.g., K2 with BOTH_RIGHT).
- **Testing Priority:** Focus on resolving SPLIT cases for all keys and testing BOTH_LEFT/BOTH_RIGHT for K2 and K3.

---

**Trajectory Evidence:** Rules derived from H01–H20. Unresolved cases require further testing.