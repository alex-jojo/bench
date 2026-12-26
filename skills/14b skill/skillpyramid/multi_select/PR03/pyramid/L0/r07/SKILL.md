---
name: multi-select-pr03-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R07**
**Observations from the example** establish the following conditions for checks A–F. Unresolved cases are noted where evidence is insufficient.

---

#### **Check A: Entity identity**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Always required** (no attribute dependency identified).  
  - **Unresolved**: No explicit rule ties this check to any of the five public attributes. The check was applied regardless of the supplier's tier or other attributes.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Always required** (no attribute dependency identified).  
  - **Unresolved**: The check was applied even though the account owner mismatched the applicant. No public attribute (e.g., `supplier_tier`) was explicitly tied to this check’s applicability.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: **Not inspected** in this trajectory.  
- **Conditions**:  
  - **Untested possibility**: Likely required when `settlement_channel = "direct"`.  
  - **Ruled out**: Not required when `settlement_channel = "platform"` (as in this case).  

---

#### **Check D: Platform payment authorization**  
- **Observation**: **Not inspected** in this trajectory.  
- **Conditions**:  
  - **Untested possibility**: Likely required when `settlement_channel = "platform"`.  
  - **Ruled out**: Not required when `settlement_channel = "direct"`.  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Required if** `data_access ≠ "none"`.  
  - **Evidence**: In this case, `data_access = "anonymous"`, and the check was applied.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Applied in this case (reward = 1).  
- **Conditions**:  
  - **Required if** `onsite_service = true`.  
  - **Evidence**: In this case, `onsite_service = true`, and the check was applied.  

---

### **Procedure for Applying Rules and Submitting the Report**
1. **Inspect checks based on public attributes**:  
   - **Check E**: Inspect if `data_access` is **not "none"**.  
   - **Check F**: Inspect if `onsite_service` is **true**.  
   - **Check C**: Inspect if `settlement_channel` is **"direct"**.  
   - **Check D**: Inspect if `settlement_channel` is **"platform"**.  
   - **Check A and B**: Always inspect, as their applicability is not tied to any public attribute.  

2. **Submit the report**:  
   - Include **only applicable checks** (based on the above rules).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**:  
     - `approve` if all applicable checks are **"consistent"**.  
     - `request_changes` if any applicable check is **defective** (e.g., "account_owner_mismatch").  

---

### **Unresolved Cases**  
- **Check A and B**: No rule links their applicability to public attributes (e.g., `supplier_tier`).  
- **Check C and D**: Only **hypothetical** conditions inferred from `settlement_channel`. Further evidence is needed to confirm.  

**Trajectory ID**: R07  
**Evidence IDs**: V1 (F), V2 (A), V3 (E), V4 (B)
