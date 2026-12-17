

### Skill: Rearrangement Rules for K1, K2, K3 Based on Card Position Cases

**Supported Rules:**
1. **For K1 (Green):**
   - **Both Left (positions 1–3):** Move the two cards to the right half (positions 4–6) in the order they appear.
   - **Both Right (positions 4–6):** No change.
   - **Split (one in left, one in right):** Move the left card to position 2 and the right card to position 5.

2. **For K2 (Blue):**
   - **Both Left (positions 1–3):** Move the two cards to the right half (positions 4–6) in the order they appear.
   - **Both Right (positions 4–6):** No change.
   - **Split (one in left, one in right):** Move both cards to the left half (positions 2 and 3), maintaining their original relative order.

3. **For K3 (Red):**
   - **Both Left (positions 1–3):** Move the two cards to the right half (positions 4–6) in the order they appear.
   - **Both Right (positions 4–6):** No change.
   - **Split (one in left, one in right):** Move the left card to position 2 and the right card to position 5.

**Applicability:**
- These rules are derived from observed patterns in trajectories (e.g., H01, H03, H05, H09) where key presses altered the queue based on the color's position case. For example:
  - **K2 in H01 (split):** B cards moved from positions 3 and 4 to 2 and 3.
  - **K3 in H09 (split):** R cards moved from positions 2 and 4 to 3 and 4.
  - **K1 in H03 (both right):** G cards remained in positions 5 and 6.

**Unresolved Cases:**
- **Ambiguity in Split Scenarios:** The exact position shifts for split cases (e.g., K1's split rule) may vary slightly depending on the initial queue. Further observations are needed to confirm consistency across all instances. 

**Citations:**
- Trajectory H01: K2 split → left cards moved to positions 2 and 3.
- Trajectory H03: K3 split → left card moved to position 3, right to 4.
- Trajectory H05: K2 both left → moved to positions 2 and 4.
- Trajectory H09: K3 split → left card moved to position 3, right to 5.