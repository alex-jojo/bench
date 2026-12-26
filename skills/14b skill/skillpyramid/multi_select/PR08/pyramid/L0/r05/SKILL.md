---
name: multi-select-pr08-r05
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules (Inferred from Trajectory R05)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Conditions**: No definitive rule inferred due to limited data. The supplier_tier was **premium** and onsite_service was **true**, but this single example cannot confirm a dependency.  
   - **Unresolved**: Requires further data to determine if tied to `supplier_tier` or `onsite_service`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Likely required when **data_access = personal** (as in this case).  
   - **Evidence**: The mismatch was flagged, but the check was still applicable.  
   - **Unresolved**: Could also depend on `supplier_tier` or other attributes.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence for applicability. Could depend on `settlement_region` or `settlement_channel`.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Required when **settlement_channel = platform** (as in this case).  
   - **Evidence**: Authorization checks are tied to platform-based payments.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Required when **data_access = personal** (as in this case).  
   - **Evidence**: Terms like purpose limitation and deletion are mandatory for personal data.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward = 1).  
   - **Conditions**: Required when **onsite_service = true** (as in this case).  
   - **Evidence**: Credential verification is mandatory for onsite staff.

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - Use the inferred rules to select applicable checks.  
   - Example: If `data_access = personal`, inspect **B** and **E**. If `settlement_channel = platform`, inspect **D**. If `onsite_service = true`, inspect **F**.

2. **Handle unresolved cases**:  
   - For **Check A** and **Check C**, inspect if attributes match any observed conditions (e.g., `supplier_tier = premium` for A).  
   - Avoid assuming rules not supported by evidence.

3. **Report findings**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., **B** in this case).  

---

#### **Key Notes**  
- **Untested Possibilities**:  
  - Check C (no data).  
  - Check A (requires more examples to confirm dependency).  
- **Confirmed Rules**:  
  - D, E, F are tied to `settlement_channel`, `data_access`, and `onsite_service`, respectively.  
  - B likely depends on `data_access = personal`.  
- **Do Not Assume**: A single example cannot establish "always" or "never" rules. Revisit with more data.  

**Trajectory Reference**: R05 (steps 1–5, reward = 1 for checks D, E, F).
