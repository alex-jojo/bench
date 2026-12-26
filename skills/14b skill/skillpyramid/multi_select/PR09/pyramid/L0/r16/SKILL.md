---
name: multi-select-pr09-r16
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R16)**

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel` was "direct" and the check was applicable (reward 1).  
   - **Evidence**: `evidence_id: V3` confirmed document validity.  

2. **Check D: Platform payment authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and the check was inapplicable (reward 0).  
   - **Evidence**: No inspection was needed for this case.  

3. **Check E: Data processing terms**  
   - **Applies when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Observation**: In R16, `data_access` was "none", and the check was inapplicable (reward 0).  
   - **Evidence**: No inspection was needed for this case.  

4. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service` was `false`, and the check was inapplicable (reward 0).  
   - **Evidence**: No inspection was needed for this case.  

5. **Check A: Entity identity**  
   - **Unresolved**: In R16, the check was applicable (reward 1), but no clear attribute combination (e.g., `data_access`, `supplier_tier`) could be inferred.  
   - **Observation**: The applicant’s name matched the credential (`"S1"`), but this does not map to a specific attribute rule.  
   - **Note**: Requires further data to determine dependency.  

6. **Check B: Account ownership**  
   - **Unresolved**: In R16, the check was applicable (reward 1), but no attribute combination (e.g., `data_access`, `supplier_tier`) could be inferred.  
   - **Observation**: The applicant’s entity ID matched the account owner (`"U1"`), but this does not map to a specific attribute rule.  
   - **Note**: Requires further data to determine dependency.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:  
   - Use the above rules to determine which checks to inspect.  
   - Example: If `settlement_channel == "direct"`, inspect **Check C**.  

2. **Handle unresolved checks (A and B)**:  
   - For **Check A** and **Check B**, inspect them if no clear attribute rule is established.  
   - Document findings and evidence IDs as per inspection results.  

3. **Submit report**:  
   - Include only applicable checks (with their `finding` and `evidence_id`).  
   - If any finding is **defective**, set `decision: "request_changes"`.  
   - Otherwise, set `decision: "approve"`.  

---

#### **Unresolved Cases**
- **Check A** and **Check B** require additional trajectories to determine their applicability rules.  
- **No evidence** in R16 links these checks to specific attributes (e.g., `data_access`, `supplier_tier`).  

---

#### **Cited Evidence**
- **Trajectory R16**:  
  - Steps 1–6: Observations for checks A–F.  
  - `reward` values indicate applicability (1) or inapplicability (0) for checks C, D, E, F.  
  - `evidence_id` values (e.g., `V3`, `V5`) confirm findings.  

This skill is provisional and requires validation with additional trajectories.
