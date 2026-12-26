---
name: multi-select-pr03-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R13**
Based on the inspection outcomes and attributes in trajectory R13, the following provisional rules are derived. These are **not definitive** and require further validation from additional data.

---

#### **Check A: Entity Identity**
- **Applicable when**: `supplier_tier` is **premium** (observed in R13).  
  - **Evidence**: Reward = 1 for check A in R13, where `supplier_tier` was "premium".  
  - **Unresolved**: No data on whether this applies to "standard" tier.  
  - **Observation**: May require verification of `supplier_tier` and `settlement_region` (e.g., domestic vs. overseas).

---

#### **Check B: Account Ownership**
- **Applicable when**: `settlement_channel` is **platform** (observed in R13).  
  - **Evidence**: Reward = 1 for check B in R13, where `settlement_channel` was "platform".  
  - **Unresolved**: No data on whether this applies to "direct" settlement_channel.  
  - **Observation**: May also depend on `data_access` (e.g., "none" in R13, but check B was still applicable).

---

#### **Check E: Data Processing Terms**
- **Inapplicable when**: `data_access` is **none** (observed in R13).  
  - **Evidence**: Reward = 0 for check E in R13, where `data_access` was "none".  
  - **Unresolved**: No data on whether this applies to "anonymous" or "personal" data_access.  
  - **Observation**: Likely **required** when `data_access` is "personal" or "anonymous".

---

#### **Other Checks (C, D, F)**
- **Check C (Direct Settlement Documents)**: No inspection in R13.  
  - **Unresolved**: No evidence of dependency on any attributes.  
- **Check D (Platform Payment Authorization)**: No inspection in R13.  
  - **Unresolved**: No evidence of dependency on any attributes.  
- **Check F (Onsite Staff Credentials)**: Not applicable in R13 (`onsite_service` = false).  
  - **Observation**: Likely **required** when `onsite_service` is **true**.

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Check A**: If `supplier_tier` is "premium", inspect.  
   - **Check B**: If `settlement_channel` is "platform", inspect.  
   - **Check E**: If `data_access` is "personal" or "anonymous", inspect.  
   - **Check F**: If `onsite_service` is true, inspect.  
   - **Checks C/D**: No evidence; inspect if other attributes suggest relevance (e.g., `settlement_region` for C).  

2. **Submit Report**:
   - Include findings from all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch` in R13).  
   - Example: In R13, checks A and B were applicable; E was not.  

---

### **Unresolved Conditions**
- **Check B**: Does `data_access` (e.g., "none") influence applicability?  
- **Check A**: Does `settlement_region` (e.g., "domestic") affect applicability?  
- **Checks C/D**: No data to infer rules.  

---

### **Citations**
- **Trajectory R13**:  
  - Step 1: Check B reward = 1 (applicable) with `settlement_channel` = "platform".  
  - Step 2: Check E reward = 0 (inapplicable) with `data_access` = "none".  
  - Step 3: Check A reward = 1 (applicable) with `supplier_tier` = "premium".  

This skill is provisional and requires further validation from additional trajectories.
