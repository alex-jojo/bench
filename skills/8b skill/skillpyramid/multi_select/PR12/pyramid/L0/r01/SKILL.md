---
name: multi-select-pr12-r01
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Observed Applicability Rules**  
1. **Check B (Account ownership)**  
   - **Applicable when**: The supplier's tier is *standard* (observed in this case).  
   - **Evidence**: In trajectory R01, check B was applied for a *standard* tier application. The reward of 1 confirms applicability.  
   - **Unresolved**: No evidence rules out applicability for *premium* tiers.  

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is *platform* (observed in this case).  
   - **Evidence**: Trajectory R01 applied check D for a *platform* channel. The reward of 1 confirms this condition.  
   - **Unresolved**: No evidence rules out applicability for *direct* channels.  

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is *anonymous* or *personal* (observed in this case).  
   - **Evidence**: Trajectory R01 applied check E for *anonymous* data access. The reward of 1 confirms this condition.  
   - **Unresolved**: No evidence rules out applicability for *none* data access.  

#### **Untested Possibilities**  
- **Check A (Entity identity)**: Could depend on `supplier_tier` or `onsite_service`, but no observations in this trajectory.  
- **Check C (Direct settlement documents)**: Could depend on `settlement_channel` being *direct*, but no observations in this trajectory.  
- **Check F (Onsite staff credentials)**: Could depend on `onsite_service` being *true*, but no observations in this trajectory.  

#### **Excluded Scenarios**  
- **Check B**: Not applicable if `supplier_tier` is *premium* (no evidence in this trajectory).  
- **Check D**: Not applicable if `settlement_channel` is *direct* (no evidence in this trajectory).  
- **Check E**: Not applicable if `data_access` is *none* (no evidence in this trajectory).  

#### **Procedure for New Applications**  
1. **Inspect checks based on observed rules**:  
   - Apply **B** if `supplier_tier` is *standard*.  
   - Apply **D** if `settlement_channel` is *platform*.  
   - Apply **E** if `data_access` is *anonymous* or *personal*.  
2. **Inspect other checks if conditions are met**:  
   - For example, check **F** if `onsite_service` is *true*.  
3. **Submit findings**: Include all applicable checks with their evidence IDs.  
4. **Decision**: Use `approve` if all applicable checks pass; otherwise, `request_changes`.  

#### **Reservations**  
- Rules are inferred from a single example. Further data is needed to confirm generalizations.  
- Unobserved checks (A, C, F) may depend on attributes not yet tested.  

**Cited Evidence**: Trajectory R01, steps 1–4.
