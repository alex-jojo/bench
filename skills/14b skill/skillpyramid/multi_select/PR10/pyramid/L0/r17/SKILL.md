---
name: multi-select-pr10-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R17**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R17, `settlement_channel` was "platform," and the check was applicable (reward = 1). The evidence included verification of the authorized entity and signature.  
   - **Unresolved**: No data on whether this rule holds for other `settlement_channel` values (e.g., "direct").  

2. **Check B (Account ownership)**  
   - **Applies when**: Possibly when `settlement_region` is **domestic** (as in R17).  
   - **Observation**: In R17, `settlement_region` was "domestic," and the check was applicable (reward = 1). The evidence matched entity IDs.  
   - **Unresolved**: No data to confirm or refute this dependency. Other attributes (e.g., `data_access`) may also influence this check.  

3. **Check A (Entity identity)**  
   - **Applies when**: Always required, or possibly when `data_access` is **none** (as in R17).  
   - **Observation**: In R17, `data_access` was "none," and the check was applicable (reward = 1). The evidence confirmed name consistency.  
   - **Unresolved**: No data to determine if this check is always required or conditional on other attributes.  

4. **Checks C, E, F**  
   - **Unresolved**: No inspections occurred in R17. Their applicability rules cannot be inferred from this data.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for **Check D** if `settlement_channel` is "platform."  
   - Use `inspect` for **Check B** if `settlement_region` is "domestic" (tentative).  
   - Use `inspect` for **Check A** if `data_access` is "none" (tentative).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., D in R17).  
   - If any applicable check has a **defective finding**, use `request_changes`.  

3. **Handle unresolved checks**:  
   - For checks with unresolved rules (C, E, F), defer inspection unless additional data or policies are available.  

---

#### **Key Notes**
- **Single example limitations**: R17 provides no evidence for checks C, E, F or definitive rules for A/B.  
- **Untested possibilities**: For example, Check B might also apply when `data_access` is "personal" or `supplier_tier` is "standard."  
- **Evidence IDs**: Use returned `evidence_id` values (e.g., "V1" for Check A in R17) in the report.  

This skill is provisional and must be refined with additional trajectories.
