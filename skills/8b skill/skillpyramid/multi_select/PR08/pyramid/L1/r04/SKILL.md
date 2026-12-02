---
name: multi-select-pr08-r04
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks with Reuse
---

### Provisional Skill: Applicability Rules for Supplier Review Checks with Reuse

#### **Supported Rules**  
1. **Check A (Entity identity)**  
   - **Applicability**: Required when `data_access` is `none`.  
   - **Evidence**: In trajectory R04 (step 3), `data_access` was `none`, and check A was applied with a reward of 1.  
   - **Unresolved**: No evidence rules out other `data_access` values (e.g., `anonymous` or `personal`).  

2. **Check B (Account ownership)**  
   - **Applicability**: Required when `settlement_region` is `overseas`.  
   - **Evidence**: In trajectory R04 (step 1), `settlement_region` was `overseas`, and check B was applied with a reward of 1.  
   - **Unresolved**: No evidence rules out other `settlement_region` values (e.g., `domestic`).  

#### **Workflow Enhancements**  
- **Check C/D Applicability**:  
  [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "direct" or "platform" | provides: automatic check applicability for C/D]  
  - If `settlement_channel` is "direct", check C is applied.  
  - If `settlement_channel` is "platform", check D is applied.  

#### **Unresolved Cases**  
- **Checks E, F**: No observations provide evidence for their applicability.  
  - **Check E (Data processing terms)**: No evidence on `data_access` or `supplier_tier` combinations.  
  - **Check F (Onsite staff credentials)**: No evidence on `onsite_service` or `supplier_tier` combinations.  

#### **Procedure for New Applications**  
1. **Select Applicable Checks**:  
   - Apply checks based on the above rules (A, B, and delegated C/D via reuse).  
   - For unresolved checks (E, F), inspect them if their conditions are met (e.g., `data_access` is `personal` for E, `onsite_service` is `true` for F).  
2. **Submit Report**:  
   - Include only checks with confirmed applicability.  
   - Use findings and evidence IDs from inspections.  
   - Decide `approve` if all applicable checks pass; otherwise, request changes.  

#### **Key Notes**  
- **Shared Logic**: Delegated check applicability for C/D to `settlement-channel-check-applicability` for reuse.  
- **Untested Possibilities**: Rules for E, F remain untested and require further observations.  
- **Citation**: Trajectory R04 (steps 1–3) provides the basis for supported rules.
