

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q12

## Application Procedure
Before pressing a key, determine the **case** for its associated color (BOTH_LEFT, BOTH_RIGHT, or SPLIT) by checking the positions of its two cards in the queue. Apply the rule corresponding to the case. If the case is unresolved, proceed with the most consistent rule or note the ambiguity.

---

## Conditional Rules

### **Key K1 (Blue - B)**

#### **BOTH_LEFT**  
- **Rule:** Swap the **second B card** (position 2 or 3) with the card in **position 4**.  
  - *Example:* If B cards are at positions 1 and 2, swap position 2 with 4.  
  - *Example:* If B cards are at positions 1 and 3, swap position 3 with 5.  

#### **SPLIT**  
- **Rule:** Move the **left B card** to the right half (position 3 or 4) and the **right B card** to the left half (position 1 or 2).  
  - *Example:* If B cards are at positions 1 and 4, move B1 to position 3 and B4 to position 2.  

#### **BOTH_RIGHT**  
- **Rule:** Move both B cards to the **left half** (positions 1–3).  
  - *Example:* If B cards are at positions 4 and 5, move them to positions 1 and 2.  

---

### **Key K2 (Green - G)**

#### **BOTH_LEFT**  
- **Rule:** Move both G cards to the **front** (positions 1 and 2).  
  - *Example:* If G cards are at positions 1 and 2, swap their positions to ensure they remain in the front.  
  - *Example:* If G cards are at positions 2 and 3, move them to positions 1 and 2.  

#### **SPLIT**  
- **Rule:** Move the **right G card** to **position 3** and leave the left G card in its original position.  
  - *Example:* If G cards are at positions 2 and 6, move G6 to position 3.  

#### **BOTH_RIGHT**  
- **Rule:** Move the **left G card** to the **front** (position 1) and the **right G card** to **position 5**.  
  - *Example:* If G cards are at positions 5 and 6, move G5 to position 1 and G6 to position 5.  

---

### **Key K3 (Red - R)**

#### **BOTH_LEFT**  
- **Rule:** Swap the two R cards.  
  - *Example:* If R cards are at positions 1 and 2, swap them to positions 2 and 1.  

#### **SPLIT**  
- **Rule:** Move the **right R card** to the **end** (position 6) and shift the left R card to the next available position.  
  - *Example:* If R cards are at positions 2 and 5, move R5 to position 6 and R2 to position 3.  

#### **BOTH_RIGHT**  
- **Rule:** Move the **right R card** to the **front** (position 1) and leave the left R card in its original position.  
  - *Example:* If R cards are at positions 5 and 6, move R6 to position 1 and leave R5 at position 5.  

---

## Unresolved Cases

### **K1 (Blue)**
- **SPLIT:** Conflicting rules exist (e.g., moving left B to right half vs. shifting positions). No clear pattern for all configurations.  
- **BOTH_RIGHT:** Some sources suggest moving to left half, others no change. Requires further testing.

### **K2 (Green)**
- **BOTH_LEFT:** Some sources suggest moving to front, others to right half. Conflicting rules for specific configurations.  
- **SPLIT:** Inconsistent behavior in step 5 (H20) where left G card was moved to position 1 instead of position 3.  
- **BOTH_RIGHT:** Rule for moving left G to front is consistent, but no evidence for other cases.

### **K3 (Red)**
- **SPLIT:** Conflicting rules (e.g., moving right R to end vs. position 4 or front).  
- **BOTH_LEFT:** Rule for swapping is consistent, but no evidence for other cases.  
- **BOTH_RIGHT:** Rule for moving right R to front is consistent, but no evidence for other cases.  

---

## Notes
- Rules are derived from observed transitions in the trajectory and are consistent with the terminal reward (reward=1) in some cases.  
- Unresolved cases may require further testing or alternative explanations.  
- The same key and case always apply the same rearrangement rule within the observed cases.