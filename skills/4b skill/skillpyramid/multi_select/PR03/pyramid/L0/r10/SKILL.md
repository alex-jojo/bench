---
name: multi-select-pr03-r10
description: |
  Skill: Determining Applicability of Supplier Review Checks Based on Public Attributes
---

### Skill: Determining Applicability of Supplier Review Checks Based on Public Attributes

#### **Applicability Rules**  
1. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **anonymous** and `settlement_region` is **domestic**.  
   - **Reason**: The check was applied in the trajectory (P1, data_access=anonymous, settlement_region=domestic), and the finding was "data_terms_missing" (indicating deletion terms were missing). The check requires all three terms (purpose, access, deletion) to be present.  

2. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Reason**: The check was applied and found consistent in the trajectory (supplier_tier=premium).  

3. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_region` is **domestic**.  
   - **Reason**: The check was applied and found consistent in the trajectory (settlement_region=domestic).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Reason**: The check was applied and found consistent in the trajectory (onsite_service=true).  

---

#### **Un-tested Possibilities**  
- **Check C (Direct Settlement Documents)**  
  - **Unverified**: The check was not applied in the trajectory. The settlement_channel is **direct**, but no evidence confirms its applicability.  
  - **Possible conditions**: Could depend on `settlement_channel` and `settlement_region` (e.g., direct payments in domestic regions).  

- **Check D (Platform Payment Authorization)**  
  - **Unverified**: The check was not applied in the trajectory. The settlement_channel is **direct**, but no evidence confirms its applicability.  
  - **Possible conditions**: Could depend on `settlement_channel` and `settlement_region` (e.g., platform payments in domestic regions).  

---

#### **Evidence-Based Exclusions**  
- **Check C and D are not ruled out** in this trajectory. A single example (e.g., direct payments in domestic regions) cannot confirm or deny their applicability.  
- **Check E is ruled out** for other combinations (e.g., data_access=personal or settlement_region=overseas), but this is not tested here.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** based on the five public attributes:  
   - **Check E**: If `data_access=anonymous` and `settlement_region=domestic`, inspect.  
   - **Check A**: If `supplier_tier=premium`, inspect.  
   - **Check B**: If `settlement_region=domestic`, inspect.  
   - **Check F**: If `onsite_service=true`, inspect.  
   - **Check C/D**: Inspect if applicable based on `settlement_channel` and other attributes (untested in this case).  

2. **Submit a report** with findings and evidence IDs for all applicable checks. Use `request_changes` if any check fails (e.g., "data_terms_missing").  

3. **Preserve alternative explanations** for untested checks (C/D) and avoid assumptions beyond the trajectory.  

---

#### **Trajectory Cite**  
- **R10 (T08)**: Check E applied (data_access=anonymous, settlement_region=domestic), finding "data_terms_missing".  
- **R10 (T08)**: Checks A, B, F applied (supplier_tier=premium, settlement_region=domestic, onsite_service=true), findings "consistent".  

This skill is derived from the trajectory’s observed conditions and the policy’s constraints on attribute-based applicability. Untested checks (C/D) require further evidence to confirm their rules.
