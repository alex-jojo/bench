

### Skill for Instance Q05: Card Rearrangement Rules

**Supported Rules:**

#### **Key K1 (Blue Inspection)**
- **BOTH_RIGHT**: When both blue cards are in positions 4–6, **move the leftmost blue card (position 4) to the front (position 1)**.  
  *Example:* Trajectory H10, H15, H18 confirm this action.
- **SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, **rotate the entire queue left by one position**.  
  *Example:* Trajectory H03, H06, H14, H17 confirm this rotation: `[1,2,3,4,5,6]` → `[2,3,4,5,6,1]`.
- **BOTH_LEFT**: When both blue cards are in positions 1–3, **swap positions 3 and 5**.  
  *Example:* Trajectory H12, H17, H19 confirm this swap.

#### **Key K2 (Red Inspection)**
- **SPLIT**: When one red card is in positions 1–3 and the other in 4–6, **swap positions 2 and 5**.  
  *Example:* Trajectory H03, H07, H10, H11, H12, H14, H17, H19 confirm this action.
- **BOTH_RIGHT**: When both red cards are in positions 4–6, **swap positions 2 and 4**.  
  *Example:* Trajectory H01, H12, H19 confirm this swap.
- **BOTH_LEFT**: No consistent rule observed; **unresolved**.

#### **Key K3 (Green Inspection)**
- **BOTH_RIGHT**: When both green cards are in positions 4–6, **swap positions 1 and 4**.  
  *Example:* Trajectory H01, H06, H09, H16, H18, H19 confirm this swap.
- **SPLIT**: When one green card is in positions 1–3 and the other in 4–6, **conflicting rules exist**:
  - **Rotate positions 1–5 left by 1** (H03, H04).
  - **Swap positions 1 ↔ 5 and 3 ↔ 4** (H16, H17).
  - **Move the right green card to position 1 and left green card to position 2** (H01, H02).
  - **Move the left green card to position 2 and right green card to position 5** (H20).
  *Unresolved:* No single rule confirmed across all sources.
- **BOTH_LEFT**: When both green cards are in positions 1–3, **conflicting rules exist**:
  - **Swap positions 2 and 6** (H16, H18).
  - **Move the second green card to position 6** (H19).
  *Unresolved:* No single rule confirmed across all sources.

---

**Applicability:**
- Apply the **supported rules** when the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches the inspected color’s card positions.
- **Avoid assumptions** for untested branches (e.g., K2’s BOTH_LEFT, K3’s SPLIT/BOTH_LEFT).

---

**Unresolved Cases:**
- **K1 (B) SPLIT**: Some sources suggest a left rotation, while others describe specific swaps (e.g., H04, H05, H20). Further testing required.
- **K2 (R) BOTH_LEFT**: No consistent rule observed.
- **K3 (G) SPLIT/BOTH_LEFT**: Conflicting rules across sources; no consensus.

---

**Trajectory Evidence:**
- **K1**: H03, H06, H10, H14, H15, H18, H19.
- **K2**: H03, H07, H10, H11, H12, H14, H17, H19.
- **K3**: H01, H06, H09, H16, H18, H19, H20.

**Action Plan:**
- Use the supported rules for confirmed branches.
- For unresolved cases, **test additional scenarios** to resolve ambiguities (e.g., K3’s SPLIT behavior, K2’s BOTH_LEFT).