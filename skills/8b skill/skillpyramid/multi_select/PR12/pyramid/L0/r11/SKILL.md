---
name: multi-select-pr12-r11
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access == "personal"`  
   - **Evidence**: In trajectory R11, check E was inspected and rewarded (reward=1) for the application with `data_access="personal"`. The check's findings relied on the presence of "purpose limitation," "access control," and "deletion" terms in the material.  
   - **Untested Possibility**: Could `supplier_tier` (e.g., "premium") also influence applicability? No evidence is provided to confirm or rule this out.  

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In trajectory R11, check F was inspected and rewarded (reward=1) for the application with `onsite_service=true`. The finding "onsite_qualification_invalid" directly linked to the `qualification_valid` field in the material.  
   - **Ruled Out**: No evidence supports applicability when `onsite_service == false`.  

3. **Check A (Entity identity)**  
   - **Applicable when**: ?  
   - **Observation**: Inspected and rewarded (reward=1) for the application, but no clear attribute correlation (e.g., `settlement_region`, `supplier_tier`, or `settlement_channel`) was observed.  
   - **Unresolved**: Could depend on attributes not tested in this case (e.g., `settlement_region == "overseas"`).  

4. **Check B (Account ownership)**  
   - **Applicable when**: ?  
   - **Observation**: Inspected and rewarded (reward=1) for the application, but no attribute correlation was observed.  
   - **Unresolved**: Could depend on attributes not tested (e.g., `settlement_channel == "platform"`).  

5. **Checks C and D (Direct settlement documents, Platform payment authorization)**  
   - **Applicable when**: ?  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: Applicability rules remain unknown.  

---

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check F** if `onsite_service == true`.  
   - Inspect **Checks A, B, C, D** based on unresolved rules (e.g., test `settlement_region`, `settlement_channel`, or `supplier_tier` in future cases).  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check F's "onsite_qualification_invalid").  
   - Example: For trajectory R11, the report included checks A, B, E, and F, with `decision="request_changes"` due to Check F's invalid finding.  

---

#### **Key Constraints**
- **Single Example Limitation**: This trajectory cannot establish universal rules (e.g., "Check E is always required").  
- **Preserved Alternatives**:  
  - Check A/B could depend on attributes not observed here.  
  - Check C/D may require testing `settlement_region` or `settlement_channel`.  
- **Material Validity**: A defective finding (e.g., Check F) does not invalidate the applicability rule.  

---

#### **Citations**
- **Check E Applicability**: Trajectory R11, step 1 (`data_access="personal"`).  
- **Check F Applicability**: Trajectory R11, step 4 (`onsite_service=true`).  
- **Unresolved Rules**: Trajectory R11 does not provide data for Checks A, B, C, D.  

This skill is provisional and requires further testing to confirm rules for unresolved checks.
