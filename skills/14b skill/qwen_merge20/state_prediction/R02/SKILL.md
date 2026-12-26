

```markdown
# Button Press Skill for Track Map Editing

## Application Procedure
1. **Identify the inspection pair** of the button being pressed (K1: AB, K2: CD, K3: BE).
2. **Determine the pre-press relationship** between the pair (direct, indirect, disconnected).
3. **Apply the corresponding edit** based on the rules below.
4. **Handle unresolved cases** by prioritizing tested rules or flagging uncertainty.

---

## Conditional Rules

### K1 (AB)
- **If AB is direct** (track exists):  
  **Add CD**.  
  *Evidence:* H01, H03, H04, H06, H17, H19, H20.
- **If AB is indirect** (connected via other stations):  
  **Add AB**.  
  *Evidence:* H01, H03, H06, H07, H12, H14, H15, H16, H17, H19.
- **If AB is disconnected** (no path):  
  **Remove a track connected to A or B** (e.g., CE, AC).  
  *Evidence:* H05, H07, H14, H15, H19.  
  *Unresolved:* H20 suggests adding AB in this case; conflicting outcomes require further testing.

---

### K2 (CD)
- **If CD is direct** (track exists):  
  **Remove CD**.  
  *Evidence:* H01, H03, H04, H06, H11, H13, H15, H16, H17, H18, H19, H20.
- **If CD is indirect** (connected via other stations):  
  **Remove AD**.  
  *Evidence:* H01, H03, H04, H13, H19.  
  *Unresolved:* H18 Step 7 added BC instead of removing AD; depends on map state.
- **If CD is disconnected** (no path):  
  **Add BC**.  
  *Evidence:* H01, H03, H04, H13, H14, H15, H17, H19.  
  *Unresolved:* H18 Step 7 added BC, but other states may vary.

---

### K3 (BE)
- **If BE is direct** (track exists):  
  **Remove BE**.  
  *Evidence:* H04, H07, H13, H15, H17, H19.
- **If BE is indirect** (connected via other stations):  
  **Add DE**.  
  *Evidence:* H01, H03, H13, H19.  
  *Unresolved:* H09 Step 6 added CD instead of DE; context-dependent.
- **If BE is disconnected** (no path):  
  **Add BE**.  
  *Evidence:* H01, H04, H06, H07, H13, H14, H15, H16, H17, H19, H20.

---

## Unresolved Cases
1. **K1 (AB)**:  
   - **Disconnected AB**: Conflicting rules between removing a connected track (H05, H19) and adding AB (H20).  
   - **Direct AB**: Adding CD is supported, but untested in other states (e.g., when AB is direct but other tracks are present).

2. **K2 (CD)**:  
   - **Indirect CD**: Some states (e.g., H18 Step 7) added BC instead of removing AD.  
   - **Disconnected CD**: Target track (BC) is consistent, but map state may affect other choices.

3. **K3 (BE)**:  
   - **Indirect BE**: Adding DE is supported, but H09 Step 6 added CD instead.  
   - **Direct BE**: No evidence for removing BE in other contexts (e.g., when BE is direct but not the only connection).

---

## Notes
- **Precedence**: Rules with the most supporting evidence (e.g., K2 removing CD when direct) are prioritized.  
- **Edge Cases**: Unresolved scenarios require further testing or context-specific logic.  
- **Track Selection**: Edits often target tracks connected to the inspection pair (e.g., AD for K2, DE for K3) or unrelated tracks (e.g., CE for K1).  
- **Consistency**: Rules apply to the **pre-press relationship** of the inspection pair; post-press state is not considered.
```