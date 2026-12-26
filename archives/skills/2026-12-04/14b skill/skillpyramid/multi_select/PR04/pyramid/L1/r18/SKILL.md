---
name: multi-select-pr04-r18
description: |
  Provisional Skill for Supplier Application Review with Reused Applicability Logic
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From **trajectory R18** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=none`, `onsite_service=true`, `supplier_tier=premium`), the following checks were applicable and their conditions are inferred:

1. **Check D: Platform Payment Authorization**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Observation**: In R18, `settlement_channel` was `platform`, and the check was successfully inspected with reward `1`.  
   - **Evidence**: `observation.evidence_id="V2"` from step 2.

2. **Check F: Onsite Staff Credentials**  
   - **Applicable when**: `onsite_service == true`  
   - **Observation**: In R18, `onsite_service` was `true`, and the check was successfully inspected with reward `1`.  
   - **Evidence**: `observation.evidence_id="V1"` from step 1.

3. **Check A: Entity Identity**  
   - **Unresolved Condition**: The check was applicable in R18, but no attributes directly correlate to its applicability. The supplier name (`S1`) matched the credential name, but this is not a public attribute.  
   - **Observation**: Reward `1` in step 4, but no attribute dependency is evident.  
   - **Note**: Requires further data to determine if it depends on `supplier_tier` or other attributes.

4. **Check B: Account Ownership**  
   - **Unresolved Condition**: The check was applicable in R18, but no clear attribute dependency is observed. The `applicant_entity_id` matched the `account_owner_entity_id`, but this is not tied to any public attribute.  
   - **Observation**: Reward `1` in step 3.  
   - **Note**: Requires additional trajectories to infer a rule.

#### **Unapplicable Checks**
- **Check C: Direct Settlement Documents**  
  - Not inspected in R18. No evidence to infer applicability rules.  
- **Check E: Data Processing Terms**  
  - Not inspected in R18. No evidence to infer applicability rules.

#### **Procedure for Future Applications**
[reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable checks]
1. **Determine applicable checks** using the shared logic for public attribute evaluation.  
2. **Inspect checks** D and F if their conditions are met (`settlement_channel=platform` or `onsite_service=true`).  
3. **Inspect checks** A and B if unresolved conditions are resolved via additional data.  
4. **Ignore checks** C and E unless new evidence suggests their applicability.  
5. **Submit a report** with findings for applicable checks and a decision of `approve` if all findings are consistent.  

#### **Unresolved Cases**
- **Check A and B**: No attribute-based rule can be inferred from R18 alone. Further trajectories are required to determine dependencies.  
- **Check C and E**: No inspection data in R18; applicability remains unknown.  

**Citations**:  
- Trajectory R18, steps 1–5, with rewards and evidence IDs (`V1`–`V4`).
