---
name: multi-select-pr08-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Observed Applicability Rules**  
Each check applies based on the following conditions, derived from the trajectory R02 (steps 1–7):

---

#### **Check A: Entity identity**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: No public attribute directly determines applicability. The check was performed regardless of the supplier’s attributes.  
- **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` or `data_access` remains untested.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: No public attribute directly determines applicability. The check was performed regardless of the supplier’s attributes.  
- **Unresolved**: Whether this check is always required or depends on attributes like `supplier_tier` or `data_access` remains untested.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: Not applicable (reward 0).  
- **Established**: Applies **only when** `settlement_channel` is **"direct"**.  
- **Evidence**: In this case, `settlement_channel` was **"platform"**, so the check was not required.  

---

#### **Check D: Platform payment authorization**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: Applies **only when** `settlement_channel` is **"platform"**.  
- **Evidence**: In this case, `settlement_channel` was **"platform"**, so the check was required.  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied in this case (reward 1).  
- **Established**: Applies **when** `data_access` is **"anonymous"** or **"personal"**.  
- **Unresolved**: Whether it also applies when `data_access` is **"none"** is untested.  
- **Evidence**: In this case, `data_access` was **"anonymous"**, and the check was required.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: Not applicable (reward 0).  
- **Established**: Applies **only when** `onsite_service` is **true**.  
- **Evidence**: In this case, `onsite_service` was **false**, so the check was not required.  

---

### **Procedure for Applying the Rules**  
1. **Identify attributes** from the application:  
   - `settlement_channel`, `data_access`, `onsite_service`.  
2. **Apply checks conditionally**:  
   - **Check C**: If `settlement_channel` is **"direct"**, inspect.  
   - **Check D**: If `settlement_channel` is **"platform"**, inspect.  
   - **Check E**: If `data_access` is **"anonymous"** or **"personal"**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check A** and **B**: Always inspect (no attribute dependency observed).  
3. **Submit report** with findings for all applicable checks.  
   - If any check has a **defective finding** (e.g., "account_owner_mismatch"), request changes.  
   - Otherwise, approve.  

---

### **Unresolved Cases**  
- **Check A** and **B**: No attribute dependency confirmed; may be always required or conditionally required.  
- **Check E**: Unclear if applicable when `data_access` is **"none"**.  

**Cite**: Trajectory R02 (steps 1–7) provides evidence for the above rules.
