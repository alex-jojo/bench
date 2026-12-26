

### Skill: Button Press Effects Based on Inspection Pair Relationship

#### **Rules:**
1. **K1 (AB):**
   - **Direct (AB exists):** Remove AB.
   - **Indirect/Disconnected (AB does not exist):** Add AB.

2. **K2 (CD):**
   - **Direct (CD exists):** Remove CD.
   - **Indirect/Disconnected (CD does not exist):** Remove a track connected to **C** (e.g., BC) or **D** (e.g., BD), typically the first such track in the map.

3. **K3 (BE):**
   - **Direct (BE exists):** Remove BE.
   - **Indirect/Disconnected (BE does not exist):** Remove a track connected to **B** (e.g., AB, BD) or **E** (e.g., AE, CE), typically the first such track in the map.

#### **Applicability:**
- These rules apply consistently across trajectories where the inspection pair’s relationship (direct, indirect, disconnected) is determined **before** the button press.
- The exact track removed in indirect/disconnected cases may vary (e.g., BC vs. BD for K2), but the **station** (C/D for K2, B/E for K3) is always targeted.

#### **Unresolved Cases:**
- **H09, Step 1:** Pressing K3 (BE) when BE is disconnected removes **AD** (connected to A/D, not B/E). This contradicts the rule, suggesting a possible exception or data inconsistency.
- **H01, Step 6:** Pressing K3 (BE) when BE is disconnected does **not** add BE, violating the rule. This may indicate an edge case or a misclassification of the relationship.

#### **Supported by:**
- **H01, H02, H03, H06, H07, H10, H13, H18, H19:** Consistent K1 and K3 behavior (add/remove AB/BE based on presence).
- **H02, H03, H06, H12:** K2 removes tracks connected to C or D (BC, BD) when CD is disconnected.

#### **Action:**
Use these rules to predict edits based on the inspection pair’s pre-press relationship. For unresolved cases, prioritize the station-based removal (C/D for K2, B/E for K3) unless evidence suggests otherwise.