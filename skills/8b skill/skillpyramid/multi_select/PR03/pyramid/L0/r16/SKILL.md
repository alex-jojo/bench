---
name: multi-select-pr03-r16
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Established Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observations**: In trajectory R16, Check A was inspected and found applicable (reward 1) regardless of attributes. No evidence rules it out.  
   - **Untested Possibility**: Could depend on `data_access` or `supplier_tier`, but this trajectory does not confirm or deny this.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is **standard**.  
   - **Observations**: In R16, `supplier_tier` is `standard`, and Check B was applied (reward 1).  
   - **Untested Possibility**: Could depend on `settlement_region` or `onsite_service`, but this trajectory does not confirm.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **anonymous**.  
   - **Observations**: In R16, `data_access` is `anonymous`, and Check E was applied (reward 1).  
   - **Untested Possibility**: Could depend on `settlement_channel` or `supplier_tier`, but this trajectory does not confirm.  

#### **Unresolved Cases**  
- **Check C (Direct Settlement Documents)**  
  - **Possibility**: Required if `settlement_channel` is **direct**.  
  - **Evidence**: Not inspected in R16, but `settlement_channel` is `platform` (not direct).  
  - **Untested**: Could depend on other attributes (e.g., `settlement_region`).  

- **Check D (Platform Payment Authorization)**  
  - **Possibility**: Required if `settlement_channel` is **platform**.  
  - **Evidence**: Not inspected in R16, but `settlement_channel` is `platform`.  
  - **Untested**: Could depend on `settlement_region` or `data_access`.  

- **Check F (Onsite Staff Credentials)**  
  - **Possibility**: Required if `onsite_service` is **true**.  
  - **Evidence**: Not inspected in R16, but `onsite_service` is `false`.  
  - **Untested**: Could depend on `supplier_tier` or `data_access`.  

#### **Procedure for Applying Rules**  
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Always include **Check A**.  
   - Include **Check B** if `supplier_tier` is `standard`.  
   - Include **Check E** if `data_access` is `anonymous`.  
   - Include **Check C** if `settlement_channel` is `direct`.  
   - Include **Check D** if `settlement_channel` is `platform`.  
   - Include **Check F** if `onsite_service` is `true`.  
3. **Inspect and Submit**: Use `inspect()` for all applicable checks, then `submit_report()` with findings and evidence IDs.  
4. **Decision**: Use `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

#### **Citations**  
- **Check A, B, E**: Trajectory R16, steps 1–3 (reward 1 for applicable checks).  
- **Unresolved Cases**: No additional evidence in R16 to confirm or refute dependencies.  

This skill is provisional and must be validated against further trajectories.
