

# Color-Driven Queue Rearrangement Skill (Instance Q08)

## Application Procedure

1. **Identify the color of the key being pressed**:  
   - K1 → Green (G)  
   - K2 → Red (R)  
   - K3 → Blue (B)  

2. **Locate the two cards of the key's color** in the current queue.  

3. **Determine the case based on their positions**:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in each half (1–3 and 4–6).  

4. **Apply the rearrangement rule for the case**:  
   - **BOTH_LEFT**: Swap the two cards with the first and third elements.  
   - **BOTH_RIGHT**: Swap the two cards with the fourth and sixth elements.  
   - **SPLIT**: Swap the left card with the first position and the right card with the fifth position.  

5. **Cost one action per press**, even if the queue remains unchanged.  

6. **Reach the goal queue** (["G93", "B96", "R7", "B38", "G74", "R93"]) to earn a reward of 1.  

---

## Conditional Rules

### **BOTH_LEFT (Cards in 1–3)**  
- Swap the two cards with the first and third elements.  
- **Example**: Pressing K3 (B) on cards at positions 1 and 3 (B94, B11) swaps them with positions 1 and 3, leaving the goal queue.  

### **BOTH_RIGHT (Cards in 4–6)**  
- Swap the two cards with the fourth and sixth elements.  
- **Example**: Pressing K1 (G) on cards at positions 4 and 6 (G55, G12) swaps them with positions 4 and 6.  

### **SPLIT (One card in each half)**  
- Swap the left card with the first position and the right card with the fifth position.  
- **Example**: Pressing K1 (G) on cards at positions 4 and 6 (G55, G12) swaps them with positions 1 and 5 (G55 → 1, G12 → 5).  

---

## Unresolved Cases

1. **Position 2–3 (BOTH_LEFT)**:  
   - The rule applies, but no explicit test case exists in the sources.  

2. **Position 2–4 (SPLIT)**:  
   - The rule applies, but no trajectory explicitly tests this scenario.  

3. **K3 (B) in SPLIT**:  
   - In some cases, the rule may not consistently move the right card to the fifth position (e.g., H02’s example where the right card moves to position 3).  

4. **K1 (G) in BOTH_RIGHT**:  
   - No evidence in the sources for this case.  

5. **K2 (R) in BOTH_LEFT**:  
   - The rule for moving cards to the right half is not fully tested.  

6. **K2 (R) in SPLIT**:  
   - The rule for moving the left card to the front is inconsistent across sources.  

---

## Evidence-Based Rules

- **Key Press Cost**: Every press costs one action, even if the queue remains unchanged.  
- **Goal Achievement**: Reaching the goal queue (["G93", "B96", "R7", "B38", "G74", "R93"]) earns a reward of 1.  
- **Consistency**: The same key and case (color and card positions) use the same rearrangement rule.  

---

## Notes on Conflicts and Ambiguities

- **SPLIT Rule Variability**: Different sources suggest varying outcomes for SPLIT (e.g., moving to front, swapping with fifth position, or rotating).  
- **Color-Specific Exceptions**: Some keys (e.g., K3) may have unique behavior for SPLIT, but this is not universally confirmed.  
- **Unverified Mechanics**: The exact mechanism of swapping within halves (e.g., swapping with adjacent cards or shifting positions) is not fully clarified.  

---

## Final Skill Summary

This skill synthesizes the most consistent rules from the sources, prioritizing the majority agreement on **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT** cases. It includes the cost of each press, the goal reward, and unresolved ambiguities where conflicting evidence exists. The skill is designed to guide an agent through the queue rearrangement process for this specific instance.