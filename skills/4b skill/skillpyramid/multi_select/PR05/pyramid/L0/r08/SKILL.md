---
name: multi-select-pr05-r08
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Condition**: Always required (no explicit attribute dependency in observed data).  
   - **Observation**: Applied and found consistent in the example. No public attribute directly links to this check.  
   - **Unresolved**: Cannot confirm a rule based on attributes due to insufficient evidence.

2. **Check B (Account Ownership)**  
   - **Condition**: Required when `supplier_tier` is **standard** (inferred from the example where `supplier_tier` is "standard" and the check was applied).  
   - **Observation**: Applied and found consistent.  
   - **Unresolved**: No direct attribute dependency in the example.

3. **Check C (Direct Settlement Documents)**  
   - **Condition**: Required when `settlement_channel` is **direct** (matches the example's `settlement_channel: "direct"`).  
   - **Observation**: Applied and found consistent.  
   - **Unresolved**: No conflicting evidence in this case.

4. **Check D (Platform Payment Authorization)**  
   - **Condition**: Not tested in this case.  
   - **Evidence**: Not applied (settlement_channel is "direct", so likely not required).  
   - **Unresolved**: Requires further data for `settlement_channel: "platform"`.

5. **Check E (Data Processing Terms)**  
   - **Condition**: Required when `data_access` is **personal** (matches the example's `data_access: "personal"`).  
   - **Observation**: Applied and found consistent.  
   - **Unresolved**: No conflicting evidence in this case.

6. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Not tested in this case.  
   - **Evidence**: Not applied (onsite_service is "false", so likely not required).  
   - **Unresolved**: Requires further data for `onsite_service: "true"`.

---

#### **Tested vs. Untested Possibilities**
- **Tested**: Checks **A, B, C, E** were applied and found consistent in this case.  
- **Untested**: Checks **D, F** were not applied.  
  - **Check D**: Could be required if `settlement_channel` is "platform".  
  - **Check F**: Could be required if `onsite_service` is "true".  

---

#### **Key Inferences**
- **Check C** and **Check E** are explicitly tied to attributes (`settlement_channel` and `data_access`, respectively).  
- **Check B** and **Check A** are untested in terms of attribute dependencies but were applied in this case.  
- **Check D** and **Check F** are not applicable here but require further evidence to confirm their conditions.  

---

#### **Procedure for Future Applications**
1. **For Check C**: Apply if `settlement_channel` is "direct".  
2. **For Check E**: Apply if `data_access` is "personal".  
3. **For Checks B, A, D, F**: Use the observed conditions (e.g., `supplier_tier: "standard"`, `settlement_channel: "direct"`, `onsite_service: "false"`) to infer applicability.  
4. **For Untested Checks**: Reserve calls for cases where attributes differ (e.g., `settlement_channel: "platform"` for Check D, `onsite_service: "true"` for Check F).  

---

#### **Report Submission Example**
If a new application has:  
- `settlement_channel: "direct"`  
- `data_access: "personal"`  
- `supplier_tier: "standard"`  
- `onsite_service: "false"`  

**Applicable Checks**: A, B, C, E.  
**Decision**: `approve` (all findings consistent).  

**Note**: Check D and F are not applied here but would require further evaluation if attributes change.
