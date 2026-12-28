---
name: multi-select-pr09-r15
description: |
  Skill: Determining Applicability of Checks Based on Public Attributes
---

### Skill: Determining Applicability of Checks Based on Public Attributes

#### **Applicability Rules**
1. **Check F (Onsite staff credentials)**  
   - **Rule**: Required if `onsite_service` is `true`.  
   - **Evidence**: In the trajectory, `onsite_service` was `true`, and Check F was successfully inspected (reward 1). The finding was "consistent," confirming the rule.  
   - **Unresolved**: No evidence from the trajectory indicates whether `onsite_service` being `false` would render Check F inapplicable.  

2. **Check A (Entity identity)**  
   - **Rule**: Not determined by public attributes.  
   - **Evidence**: The trajectory shows Check A was applied (reward 1), but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly relate to entity name comparisons.  
   - **Unresolved**: The policy may require Check A regardless of attributes, but this cannot be confirmed from the single trajectory.  

3. **Check B (Account ownership)**  
   - **Rule**: Not determined by public attributes.  
   - **Evidence**: The trajectory shows Check B was applied (reward 1), but the public attributes do not include entity IDs or account ownership details.  
   - **Unresolved**: The policy may require Check B regardless of attributes, but this cannot be confirmed from the single trajectory.  

#### **Procedure for Applying Rules**
1. **Check F**:  
   - If `onsite_service` is `true`, inspect Check F.  
   - Use `inspect("F")` and evaluate the findings.  

2. **Other Checks (A, B, C, D, E)**:  
   - **No definitive rules** can be inferred from the trajectory.  
   - Inspect all checks as per the organization’s fixed policy, but prioritize checks that align with known attributes (e.g., Check F for `onsite_service`).  

#### **Reporting**
- Submit a report containing **only applicable checks** with their findings and evidence IDs.  
- Use `submit_report(application_id, report)` with the `decision` field set to:  
  - `approve` if all findings are consistent.  
  - `request_changes` if any finding is defective (e.g., "account_owner_mismatch" in the trajectory).  

#### **Unresolved Cases**
- The applicability of Checks A, B, C, D, E cannot be determined from this trajectory.  
- The policy may require these checks based on attributes not explicitly tied to the public attributes listed.  

#### **Citation**
- Trajectory ID: `R15`, Step 1–4.  
- Check F was applied when `onsite_service` was `true`, confirming its dependency on this attribute.  

This skill provides a provisional rule for Check F while acknowledging the need for further evidence to determine the applicability of other checks.
