---
name: multi-select-ol03-r03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The system enforces that each catalog section must appear **exactly once** in the draft with **correct field values**. Duplicate sections (same `section` ID and fields) are invalid and result in a reward of 0, even if the first copy was correct.  

**Supported Rules:**  
1. **Section Uniqueness:** A section cannot be added more than once.  
   - **Evidence:** The trajectory includes two copies of section `a` (same fields), which failed submission. The second addition was rejected, and the draft remained unchanged.  
   - **Applicability:** This rule applies to all sections.  

2. **Field Accuracy:** A section earns a reward only if its fields match the reference values for the first time.  
   - **Evidence:** The first `write_section` for `a` was rewarded (reward=1), but the second attempt (duplicate) earned 0.  

**Untested Possibility:**  
Could the system allow a section to be added again with **different fields** (e.g., corrected later)?  
- **Unresolved Alternative:** The policy does not address this. The trajectory does not include a case where a section is re-added with modified fields.  

**Excluded Possibility:**  
A section can **never** be added multiple times with identical fields.  
- **Evidence:** The second `a` section in the trajectory was rejected, and the draft retained only the first copy.  

**Alternative Explanation:**  
The submission failure may have been due to the duplicate section, but the system could have allowed correction of the duplicate if fields were updated. However, the policy explicitly prohibits duplicates, regardless of field correctness.
