

### Skill: Determine Team Ownership Based on File Path

**Guidance:**  
To assign the correct team label to a file path, evaluate the following conditions in order:

1. **Condition 1 (Payments Team):**  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` **and** contains the directory component `custom`, the file belongs to `@example/payments`.  
   *Supporting Trajectory IDs:* H07, H12  

2. **Condition 2 (Quality Team):**  
   If the path starts with `sdk/tests/` **and** contains the directory component `generated`, the file belongs to `@example/quality`.  
   *Supporting Trajectory IDs:* H06, H08, H09, H17  

3. **Condition 3 (Core Team):**  
   If the file is in `sdk/src/` **and** contains the directory component `custom`, the file belongs to `@example/core`.  
   *Supporting Trajectory IDs:* H15, H16  

**Default:**  
If none of the above conditions are met, assign the file to `@example/core`.  
*Supporting Trajectory IDs:* H02, H05, H10, H14, H19  

---

### Unresolved Alternatives:  
- **Generated Files in `sdk/tests/` with `models`:**  
  Trajectory H13 shows that a file in `sdk/tests/orders/v1/generated/models/...` was incorrectly labeled `@example/quality`. This suggests the presence of `models` might override the `generated` rule, but no clear pattern is evident from the data. Further analysis is needed to determine if `models` affects the team assignment.  

- **Version Differences (`v1` vs `v2`):**  
  Trajectory H13 (v1) and H08 (v2) both contain `generated` and `models`, yet only H13 was incorrectly labeled. This indicates version may not directly affect the team, but could interact with other factors like file type or directory depth.  

- **File Extension Impact:**  
  Trajectory H02 (`.ts`) was correctly labeled `@example/core`, while H01 (`.py`) was incorrectly labeled `@example/core`. This suggests file type may influence team assignment, but the exact rule remains unclear.  

---

### Summary:  
Use the three conditions above in order, defaulting to `@example/core` if none apply. Resolve ambiguities like `models` or version differences with additional data.