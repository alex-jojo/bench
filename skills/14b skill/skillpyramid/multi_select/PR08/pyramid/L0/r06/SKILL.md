---
name: multi-select-pr08-r06
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Observed Applicability Rules (from trajectory R06)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R06, `settlement_channel` was `"platform"`, and the check was applied with reward 1.  
   - **Unresolved**: No data on whether this check is required for `settlement_channel == "direct"`.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: In R06, `data_access` was `"anonymous"` (non-"none"), and the check was applied with reward 1.  
   - **Unresolved**: No data on whether this check is required for `data_access == "none"`.

3. **Check A (Entity identity)**  
   - **Applies always?**  
   - **Evidence**: Applied in R06 with reward 1, but no attributes directly linked to this check (supplier name is not a public attribute).  
   - **Unresolved**: Cannot confirm dependency on any attributes; may be universally required.

4. **Check B (Account ownership)**  
   - **Applies always?**  
   - **Evidence**: Applied in R06 with reward 1, but no attributes directly linked to this check (account owner ID is not a public attribute).  
   - **Unresolved**: Cannot confirm dependency on any attributes; may be universally required.

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested**:  
  - Whether checks C (Direct settlement documents) and F (Onsite staff credentials) are required for any attributes.  
  - Whether checks A and B are conditional on attributes like `supplier_tier` or `onsite_service`.  

- **Ruled Out**:  
  - No evidence suggests checks D or E are required for attributes outside their observed conditions (e.g., `settlement_channel == "direct"` or `data_access == "none"`).  

---

#### **Procedure for Applying Rules**

1. **Inspect checks D and E first** based on observed attributes:  
   - If `settlement_channel == "platform"`, inspect D.  
   - If `data_access != "none"`, inspect E.  

2. **Inspect checks A and B** unconditionally (as no attributes are known to trigger them).  

3. **For checks C and F**:  
   - No evidence from this trajectory; defer until additional data is available.  

4. **Submit report**:  
   - Include findings for all applicable checks (e.g., D, E, A, B in R06).  
   - Use `request_changes` if any finding is defective (e.g., B's `account_owner_mismatch` in R06).  

---

#### **Caveats**

- **Single-trajectory limitations**: Cannot confirm universal rules for checks A and B.  
- **No data on checks C and F**: Their applicability remains unresolved.  
- **Preserve alternatives**: For example, check A might depend on `supplier_tier == "premium"` (as in R06), but this is unverified.  

**Cite**: Trajectory R06, steps 1–5.
