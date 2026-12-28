---
name: multi-select-pr07-r17
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules Based on Public Attributes**  
Each check is required based on at most two of the five public attributes. The following rules are inferred from the trajectory (R17, steps 1–5):

1. **Check B (Account Ownership)**  
   - **Applicability**: Always required (no attribute dependency observed in this case).  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings, regardless of attributes.  
   - **Unresolved**: No explicit attribute (e.g., `supplier_tier`, `settlement_region`) is tied to this check in the trajectory.  

2. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel = "platform"`.  
   - **Evidence**: The check was done (reward = 1) for `settlement_channel = "platform"`.  
   - **Unresolved**: No other attribute (e.g., `settlement_region`, `data_access`) influences this check in this case.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when `data_access = "anonymous"`.  
   - **Evidence**: The check was done (reward = 1) for `data_access = "anonymous"`.  
   - **Unresolved**: The presence of "access_control" in terms is not tied to attributes in this case.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when `onsite_service = true`.  
   - **Evidence**: The check was done (reward = 1) for `onsite_service = true`.  
   - **Unresolved**: No other attribute (e.g., `supplier_tier`, `settlement_channel`) influences this check in this case.  

---

**Untested Possibilities vs. Evidence-Ruled Out**  
- **Untested**: Check A (Entity Identity) is not explicitly required in this case. No attribute (e.g., `supplier_tier`, `settlement_region`) is tied to it in the trajectory.  
- **Ruled Out**: Check C (Direct Settlement Documents) is not required here because `settlement_channel = "platform"` (not "direct").  

---

**Procedure for Applying Rules**  
1. **Check B**: Always required. Inspect regardless of attributes.  
2. **Check D**: If `settlement_channel = "platform"`, inspect.  
3. **Check E**: If `data_access = "anonymous"`, inspect.  
4. **Check F**: If `onsite_service = true`, inspect.  

**Report Submission**  
- Include all applicable checks (B, D, E, F) with findings and evidence IDs.  
- Decision: `approve` if all checks are consistent; `request_changes` if any finding is defective.  

**Unresolved Cases**  
- Check A and Check C require further evidence to determine applicability.  
- The applicability of Check B remains untested beyond this trajectory.  

**Cited Trajectory**  
- **R17, Step 1**: Check D applied (`settlement_channel = "platform"`).  
- **R17, Step 2**: Check E applied (`data_access = "anonymous"`).  
- **R17, Step 3**: Check F applied (`onsite_service = true`).  
- **R17, Step 4**: Check B applied (no attribute dependency observed).
