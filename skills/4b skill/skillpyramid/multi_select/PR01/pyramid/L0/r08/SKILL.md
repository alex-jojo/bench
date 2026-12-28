---
name: multi-select-pr01-r08
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
Based on the recorded trajectory (R08, step 5), the following rules are inferred for check applicability:  

#### **Check C (Direct settlement documents)**  
- **Applicability**: Required when `settlement_channel` is **direct**.  
  - **Evidence**: The application has `settlement_channel = "direct"` (from the profile), and Check C was inspected and found consistent (reward = 1).  
  - **Untested possibility**: Could this check also apply when `settlement_region` is overseas? The trajectory does not test this, so it remains unresolved.  

#### **Check F (Onsite staff credentials)**  
- **Applicability**: Required when `onsite_service` is **true**.  
  - **Evidence**: The application has `onsite_service = true`, and Check F was inspected and found consistent (reward = 1).  
  - **Untested possibility**: Could this check apply when `data_access` is "anonymous"? The trajectory does not test this, so it remains unresolved.  

#### **Other Checks (A, B, E)**  
- **Applicability**: Not determined by the recorded evidence.  
  - **Check A (Entity identity)**: Applied in the trajectory, but no attributes (e.g., `supplier_tier`, `settlement_region`) are explicitly tied to its requirement.  
  - **Check B (Account ownership)**: Applied in the trajectory, but no attributes are explicitly tied to its requirement.  
  - **Check E (Data processing terms)**: Not inspected in the trajectory.  

### Policy Implications  
- **Always/never rules**: Not established. A single example (e.g., Check C) cannot confirm a universal rule.  
- **Unresolved cases**: Checks D (Platform payment authorization) and E (Data processing terms) are untested.  
- **Material validity**: All inspected checks (A, B, C, F) were found consistent, leading to a "approve" decision.  

### Report Submission Procedure  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** (determined by the above rules).  
3. **Use findings and evidence IDs** from successful inspections (e.g., Check C: `evidence_id = "V2"`).  
4. **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

### Cited Evidence  
- **Trajectory R08**: Checks A, B, C, F were applied and found consistent.  
- **Check C**: `settlement_channel = "direct"` → applicable.  
- **Check F**: `onsite_service = true` → applicable.  

This skill preserves alternative explanations and adheres to the fixed review policy.
