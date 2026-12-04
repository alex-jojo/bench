---
name: multi-select-pr08-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Each check is evaluated based on **two public attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). The following rules are derived from **trajectory R13**:

---

#### **Check A: Entity Identity**
- **Applicable always** (independent of attributes).  
  - **Observation**: Inspected in R13 with reward `1` (applies). No attributes correlate with this check.  
  - **Evidence**: Step 5, reward `1`.

---

#### **Check B: Account Ownership**
- **Applicable always** (independent of attributes).  
  - **Observation**: Inspected in R13 with reward `1` (applies). No attributes correlate with this check.  
  - **Evidence**: Step 1, reward `1`.

---

#### **Check C: Direct Settlement Documents**
- **Applicable if `settlement_channel` is `direct`**.  
  - **Observation**: In R13, `settlement_channel` is `platform`, and check C was **not included** in the report (reward `0`).  
  - **Evidence**: Step 4, reward `0`.

---

#### **Check D: Platform Payment Authorization**
- **Applicable if `settlement_channel` is `platform`**.  
  - **Observation**: In R13, `settlement_channel` is `platform`, and check D was **included** in the report (reward `1`).  
  - **Evidence**: Step 6, reward `1`.

---

#### **Check E: Data Processing Terms**
- **Applicable if `data_access` is `anonymous` or `personal`** (i.e., not `none`).  
  - **Observation**: In R13, `data_access` is `anonymous`, and check E was **included** in the report (reward `1`).  
  - **Evidence**: Step 3, reward `1`.

---

#### **Check F: Onsite Staff Credentials**
- **Unresolved**:  
  - **Observation**: In R13, `onsite_service` is `false`, but check F was **included** in the report (reward `0`). This contradicts the expected rule (`onsite_service: true` → applicable).  
  - **Evidence**: Step 2, reward `0`.  
  - **Unresolved Case**: Whether `data_access` or other attributes influence this check is unclear. Requires further data.

---

### **Procedure for Future Applications**
1. **Inspect checks A and B always** (no attribute conditions).  
2. **Inspect check C if `settlement_channel` is `direct`**.  
3. **Inspect check D if `settlement_channel` is `platform`**.  
4. **Inspect check E if `data_access` is `anonymous` or `personal`**.  
5. **Inspect check F only if `onsite_service` is `true`** (but verify with additional data due to unresolved conflict in R13).  

### **Report Submission**
- Include **only checks with reward `1`** (applies) or **defective findings** (e.g., inconsistent data).  
- Use findings and evidence IDs from inspections.  
- **Decision**:  
  - `approve` if all applicable checks are consistent.  
  - `request_changes` if any defective finding is found in applicable checks.

---

### **Unresolved Cases**
- **Check F**: Requires further data to confirm whether `onsite_service` or other attributes determine applicability.  
- **Check C**: Confirmed rule (`settlement_channel: direct` → applies), but no counterexamples in the provided data.  

**Cite**: Trajectory R13, steps 1–7.
