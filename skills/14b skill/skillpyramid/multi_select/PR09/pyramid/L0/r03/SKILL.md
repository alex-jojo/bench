---
name: multi-select-pr09-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check A (Entity identity)**  
   - **Applicable when**: Always required (no attribute dependency observed).  
   - **Evidence**: Performed in R03 (step 3) with reward `1`.  
   - **Unresolved**: No attribute dependency identified; further data needed to confirm if this is a universal requirement.

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Evidence**: Performed in R03 (step 2) with reward `1`.  
   - **Unresolved**: No counterexamples; confirm if this rule holds for other `platform` applications.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Performed in R03 (step 1) with reward `1`.  
   - **Unresolved**: No counterexamples; confirm if this rule holds for other `onsite_service: true` applications.

---

#### **Untested Possibilities vs. Ruled-Out Conditions**

- **Untested**:  
  - Checks **B, C, E** remain unobserved in this trajectory. No evidence to determine their applicability conditions.  
  - Whether **Check A** is always required or depends on attributes like `data_access` or `supplier_tier`.  

- **Ruled Out**:  
  - **Check C (Direct settlement documents)** is not required when `settlement_channel` is **platform** (R03).  
  - **Check B (Account ownership)** was not performed in R03, but no evidence suggests it applies to this configuration.  

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attributes**:  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - Always inspect **Check A**.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (from above).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is **defective** (e.g., `onsite_qualification_invalid` in R03), set decision to **`request_changes`**.  

---

#### **Citations**

- **Trajectory R03**:  
  - **Check F** (step 1): `onsite_service: true` → reward `1`.  
  - **Check D** (step 2): `settlement_channel: platform` → reward `1`.  
  - **Check A** (step 3): Always performed → reward `1`.  

- **Unresolved**: No data on checks **B, C, E** or attribute dependencies for **Check A**.  

---

#### **Notes**

- A single trajectory cannot confirm universal rules (e.g., **Check A** might depend on other attributes).  
- Do not assume checks are always required unless explicitly supported by multiple trajectories.
