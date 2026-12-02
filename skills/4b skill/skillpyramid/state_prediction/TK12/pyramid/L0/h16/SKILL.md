---
name: state-prediction-tk12-h16
description: |
  Skill: V1 Valve Effects Based on A-B Comparison
---

```markdown
### Skill: V1 Valve Effects Based on A-B Comparison

**Rules:**
- **When V1 is opened**, the effect on tanks A, B, C, D depends on the comparison between **A and B**:
  - **HIGH (A > B)**:  
    - A decreases by 1, B stays the same, C increases by 1, D decreases by 1.
  - **EQUAL (A = B)**:  
    - A decreases by 1, B stays the same, C and D remain unchanged.
  - **LOW (A < B)**:  
    - A decreases by 1, B stays the same, C increases by 1, D remains unchanged.

**Applicability:**
- This skill is derived from trajectory **H16**, where V1 was opened four times with the observed before/after states. The effects align with the comparison logic for each case.

**Unresolved Cases:**
- **D = 0**: If D would be reduced below 0 (e.g., D = 0 in LOW case), it is clamped to 0. This is not tested in the trajectory but is consistent with the problem’s rules.
- **Other comparisons**: This skill only covers A-B comparisons. Other valves (V2, V3) are not tested here.

**Tested Possibility:**
- The trajectory confirms that **HIGH** and **LOW** cases for V1 both cause **C +1**, but **D -1** in HIGH and **D 0** in LOW. This is consistent with the observed steps.

**Unconfirmed Possibility:**
- The **EQUAL** case reduces A by 1 but leaves C/D unchanged. This is supported by the third step in the trajectory but may not hold in other scenarios (e.g., if C/D are at 0).
```
