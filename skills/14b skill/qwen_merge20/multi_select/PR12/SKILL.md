

# Supplier Application Review Skill for PR12

## Application Procedure

1. **Identify Application Attributes**:  
   Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.

2. **Apply Conditional Checks**:  
   - **Check D (Platform payment authorization)**: Apply if `settlement_channel == "platform"`.  
   - **Check E (Data processing terms)**: Apply if `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Check C (Direct settlement documents)**: Apply if `settlement_channel == "direct"`.  
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service == true`.  
   - **Check A (Entity identity)**: Always apply (no attribute dependency confirmed).  
   - **Check B (Account ownership)**: Always apply (no attribute dependency confirmed).  

3. **Inspect and Report**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Include findings and evidence IDs from successful inspections in the report.  
   - Submit `request_changes` if any applicable check has a defective finding (e.g., `onsite_qualification_invalid`, `subject_identity_mismatch`).  
   - Use `approve` only if all applicable checks are consistent.  

---

## Conditional Rules

| **Check ID** | **Applicability Condition**                                                                 | **Evidence**                                                                 |
|--------------|---------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| **D**        | `settlement_channel == "platform"`                                                        | Confirmed in R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20. |
| **E**        | `data_access != "none"` (i.e., "anonymous" or "personal")                                 | Confirmed in R01, R02, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20. |
| **C**        | `settlement_channel == "direct"`                                                          | Confirmed in R02, R03, R04, R05, R06, R07, R08, R09, R10, R12, R13, R14, R15, R16, R17, R18, R19, R20. |
| **F**        | `onsite_service == true`                                                                  | Confirmed in R02, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20. |
| **A**        | Always apply (no attribute dependency confirmed)                                            | Observed in R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20. |
| **B**        | Always apply (no attribute dependency confirmed)                                            | Observed in R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20. |

---

## Unresolved Cases

1. **Check C**:  
   - **Conflict**: In R18 and R19, `settlement_channel == "direct"` did not trigger Check C (reward=0), contradicting the general rule.  
   - **Action**: Apply Check C if `settlement_channel == "direct"` but verify material validity.  

2. **Check B**:  
   - **Observation**: In R20, Check B applied when `settlement_region == "domestic"` and `applicant_entity_id == account_owner_entity_id`.  
   - **Uncertainty**: No evidence for other `settlement_region` values or mismatched entity IDs.  

3. **Check A**:  
   - **Observation**: In R17 and R18, Check A applied when `onsite_service == true` or `supplier_tier == "premium"`.  
   - **Uncertainty**: No clear attribute dependency; may be universally required or conditional.  

4. **Check F**:  
   - **Conflict**: In R14, R18, and R19, `onsite_service == true` did not trigger Check F (reward=0).  
   - **Action**: Apply Check F if `onsite_service == true` but confirm material validity.  

5. **Check B**:  
   - **Observation**: In R17, Check B applied when `supplier_tier == "premium"`.  
   - **Uncertainty**: No evidence for `supplier_tier == "standard"`; may be tier-dependent.  

---

## Policy Constraints

- **Attribute Limits**: Each check depends on at most two attributes (e.g., `settlement_channel` for D, `data_access` for E).  
- **Material Validity**: Defective material does not negate applicability (e.g., Check F with invalid credentials is still required if `onsite_service == true`).  
- **No Universal Rules**: Single examples (e.g., R18 for Check C) cannot confirm or deny universal applicability.  

---

## Example Application

**Application Attributes**:  
- `settlement_channel: "direct"`  
- `data_access: "personal"`  
- `onsite_service: false`  
- `supplier_tier: "standard"`  

**Applicable Checks**:  
- **C** (direct settlement), **E** (data access: personal), **A**, **B**.  
- **Skip**: D (platform), F (onsite_service: false).  

**Report**:  
- Include findings for C, E, A, B.  
- If any finding is defective (e.g., E has missing terms), use `request_changes`.  
- Otherwise, approve.  

---

**Citations**: R01–R20.  
**Note**: This skill is provisional and requires validation with additional trajectories.