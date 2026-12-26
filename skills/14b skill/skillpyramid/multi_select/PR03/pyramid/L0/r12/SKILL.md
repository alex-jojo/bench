---
name: multi-select-pr03-r12
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Derived from Trajectory R12**
- **Check E (Data processing terms):**  
  **Applies when `data_access` is "personal"**.  
  - In trajectory R12, `data_access` was "personal", and the inspection returned `reward: 1` (indicating applicability). The check required verification of purpose limitations, access controls, and deletion terms, which were present in the material.  
  - **Observation:** This rule is supported by the direct correlation between `data_access: personal` and the successful inspection of Check E.

- **Check A (Entity identity):**  
  **Applies when the applicant’s name matches the credential name** (material-level condition, not directly tied to public attributes).  
  - In trajectory R12, the check was applicable (`reward: 1`) despite `onsite_service: false` and `supplier_tier: standard`.  
  - **Unresolved:** No public attributes are explicitly tied to Check A’s applicability. This may require further data to confirm if it is always required or conditional on other factors (e.g., `supplier_tier` or `onsite_service`).

- **Check B (Account ownership):**  
  **Applies when the applicant’s entity ID matches the account owner’s entity ID** (material-level condition).  
  - In trajectory R12, the check was applicable (`reward: 1`) with `supplier_tier: standard` and `settlement_region: domestic`.  
  - **Unresolved:** No public attributes are explicitly tied to Check B’s applicability. Like Check A, this may be always required or conditional on other factors.

#### **Untested Possibilities and Exclusions**
- **Checks C, D, F:**  
  - **No evidence** of applicability in trajectory R12.  
  - **Check C (Direct settlement documents):** May apply if `settlement_channel` is "direct" (as in R12), but this was not inspected.  
  - **Check D (Platform payment authorization):** Likely applies if `settlement_channel` is "platform", but not tested here.  
  - **Check F (Onsite staff credentials):** May apply if `onsite_service: true`, but `onsite_service: false` in R12.  
  - **Observation:** These checks are **not ruled out** but remain **untested** in this case.

#### **Procedure for Applying Rules**
1. **Inspect Check E** if `data_access` is "personal". Use the returned `evidence_id` and `finding` in the report.  
2. **Inspect Checks A and B** if material-level conditions (name match, entity ID match) are present. These checks are **always required** unless further data contradicts this.  
3. **For other checks (C, D, F):**  
   - Inspect **only if** their conditions are met (e.g., `settlement_channel: direct` for Check C, `onsite_service: true` for Check F).  
   - If untested, omit from the report unless required by policy.  

#### **Report Submission**
- Include only applicable checks (e.g., A, B, E in R12) with their findings and evidence IDs.  
- Use `decision: approve` if all applicable checks are "consistent"; otherwise, `request_changes`.  

#### **Unresolved Cases**
- **Check A and B:** No public attributes are confirmed to govern their applicability. Further data is needed to determine if they are always required or conditional.  
- **Checks C, D, F:** No evidence of applicability in this trajectory. Their conditions remain unverified.  

**Cited Trajectory:** R12 (steps 1–4).  
**Note:** This skill is provisional and must be validated with additional trajectories.
