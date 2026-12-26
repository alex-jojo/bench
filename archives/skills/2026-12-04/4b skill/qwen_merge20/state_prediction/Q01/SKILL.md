

# Markdown Skill: Color-Specific Card Rearrangement

## Application Procedure

1. **Identify the two cards of the color assigned to the key** (K1: Red, K2: Blue, K3: Green).
2. **Determine their positions** in the queue:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
3. **Apply the corresponding rearrangement rule** based on the case (BOTH_LEFT, BOTH_RIGHT, SPLIT).

---

## Conditional Rules

### **BOTH_LEFT (Both cards in positions 1–3)**
- **Swap the two cards**.  
  - Example: Pressing K1 (R) swaps R cards in positions 1–3.

### **BOTH_RIGHT (Both cards in positions 4–6)**
- **Swap the two cards**.  
  - **Note**: Some sources (e.g., H02, H03) suggest moving one card to the front or swapping, but this rule is **not fully consistent** across all cases.  
  - **Unresolved**: The exact movement for BOTH_RIGHT may vary based on the key or trajectory.

### **SPLIT (One card in each half)**
- **Swap the two cards between the halves**.  
  - **Note**: Some sources (e.g., H09, H11) suggest moving the second card to the end or swapping, but this rule is **not universally defined**.  
  - **Unresolved**: The exact mechanism for SPLIT may vary by key (e.g., K1, K2, K3) and trajectory.

---

## Supported Rules

- **General Rule**: Pressing a key swaps the two cards of the assigned color, regardless of their initial positions.  
  - **Evidence**: H01, H05, H06, H07, H12, H19 confirm this behavior in most cases.  
  - **Example**: Pressing K2 (B) swaps B cards in steps 1, 3, and 4.

- **Position-Based Rearrangement**:  
  - **BOTH_LEFT**: Swap cards within the left half.  
  - **BOTH_RIGHT**: Swap cards within the right half.  
  - **SPLIT**: Swap cards between the halves (e.g., move one to the front and one to the back).

---

## Unresolved Cases

1. **BOTH_RIGHT Behavior**:  
   - **Conflict**: Some sources (e.g., H02, H03) indicate that both cards are swapped, while others (e.g., H04, H13) suggest moving one card to the front.  
   - **Uncertainty**: The rule for BOTH_RIGHT may vary based on the key or trajectory.

2. **SPLIT Behavior**:  
   - **Conflict**: Some sources (e.g., H09, H11) suggest moving the second card to the end, while others (e.g., H07, H12) suggest swapping between halves.  
   - **Uncertainty**: The exact mechanism for SPLIT may depend on the key and observed trajectory.

3. **Key-Specific Rules**:  
   - **K1 (R)**: Some sources (e.g., H03, H11) suggest moving split cards to the left half.  
   - **K2 (B)**: Some sources (e.g., H02, H07) suggest swapping, while others (e.g., H04, H13) suggest moving cards to the front.  
   - **K3 (G)**: Some sources (e.g., H09, H11) suggest moving the second card to the end, while others (e.g., H07, H12) suggest swapping.

---

## Evidence and Examples

- **Trajectory H01**: K2 (B) swaps B cards in both halves, with one exception (step 3).  
- **Trajectory H05**: K1 (R), K2 (B), K3 (G) consistently swap cards, leading to the goal.  
- **Trajectory H12**: K1 (R), K2 (B), K3 (G) swap cards regardless of their positions, achieving the goal.  
- **Trajectory H19**: K1, K2, K3 swap cards in all cases, confirming the general rule.

---

## Conclusion

The skill is based on the **general rule** that pressing a key swaps the two cards of the assigned color, regardless of their positions. However, **specific cases (BOTH_RIGHT and SPLIT)** may have **varied rules** based on the key and observed trajectory. The skill includes the majority of supported rules but acknowledges unresolved conflicts in the **BOTH_RIGHT** and **SPLIT** cases.