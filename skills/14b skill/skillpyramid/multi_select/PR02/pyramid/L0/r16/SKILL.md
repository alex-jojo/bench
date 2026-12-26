---
name: multi-select-pr02-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicable Checks and Conditions (Based on R16 Trajectory)
1. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and the inspection returned `finding: "consistent"` with reward `1`. This confirms the check applies under this condition.  
   - **Untested possibilities**: Whether it also applies for other `settlement_channel` values (e.g., "platform") are untested.  

2. **Check E: Data processing terms**  
   - **Applicable when**: `data_access == "personal"`  
   - **Observation**: In R16, `data_access` was "personal", and the inspection returned `finding: "consistent"` with reward `1`.  
   - **Untested possibilities**: Whether it also applies for `data_access == "anonymous"` is untested.  

3. **Check A: Entity identity**  
   - **Observation**: Inspected in R16 with reward `1`. The `supplier_name` matched the credential name (`"S1"`).  
   - **Unclear dependency**: No public attribute explicitly links to this check. It may depend on internal logic or other unobserved factors.  

4. **Check B: Account ownership**  
   - **Observation**: Inspected in R16 with reward `1`. The `applicant_entity_id` matched the `account_owner_entity_id` (`"U1"`).  
   - **Unclear dependency**: No public attribute explicitly links to this check. It may depend on internal logic or other unobserved factors.  

5. **Check D: Platform payment authorization**  
   - **Untested**: Not inspected in R16. The `settlement_channel` was "direct", so this check may only apply when `settlement_channel == "platform"` (untested).  

6. **Check F: Onsite staff credentials**  
   - **Untested**: Not inspected in R16. The `onsite_service` was `false`, so this check may only apply when `onsite_service == true` (untested).  

---

#### Procedure for Applying Rules
1. **Identify public attributes** from the application (e.g., `settlement_channel`, `data_access`, etc.).  
2. **Trigger checks** based on observed conditions:  
   - Always inspect **Check C** if `settlement_channel == "direct"`.  
   - Always inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check A** and **Check B** if their conditions are unclear (no rule yet).  
   - Do **not** inspect **Check D** or **Check F** unless their respective attributes (`settlement_channel == "platform"`, `onsite_service == true`) are met.  
3. **Submit a report** with findings for all applicable checks. Use `decision: "approve"` if all findings are "consistent"; otherwise, use `request_changes`.  

---

#### Notes
- **Unresolved conditions**: Rules for Checks A, B, D, and F are not confirmed due to limited data.  
- **No always/never rules**: Single examples cannot establish universal applicability.  
- **Evidence IDs**: Use the `evidence_id` returned by `inspect` for each check in the report.  

**Cited Trajectory**: R16 (Steps 1–5).
