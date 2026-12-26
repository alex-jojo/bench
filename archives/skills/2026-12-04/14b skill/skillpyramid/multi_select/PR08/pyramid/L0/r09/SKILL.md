---
name: multi-select-pr08-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules Inferred from Trajectory R09
**Check D: Platform payment authorization**  
- **Applies when**: `settlement_channel == "platform"`  
- **Observation**: In R09, the application had `settlement_channel: platform`, and the first inspection of Check D was rewarded with 1, confirming applicability.  
- **Untested cases**: Whether this check applies when `settlement_channel == "direct"` (no evidence in this trajectory).

**Check B: Account ownership**  
- **Applies when**: Unresolved (no attributes directly tied to this check in this trajectory).  
- **Observation**: The check was inspected and rewarded with 1, but the attributes (`settlement_region`, `settlement_channel`, etc.) did not provide a clear condition.  
- **Untested cases**: Whether this check depends on `data_access` or `supplier_tier` (not determined here).

**Check F: Onsite staff credentials**  
- **Applies when**: `onsite_service == true`  
- **Observation**: The application had `onsite_service: true`, and the first inspection of Check F was rewarded with 1.  
- **Untested cases**: Whether this check applies when `onsite_service == false` (no evidence in this trajectory).

**Check A: Entity identity**  
- **Applies when**: Unresolved (no attributes directly tied to this check in this trajectory).  
- **Observation**: The check was inspected and rewarded with 1, but no attribute combination was explicitly linked.  
- **Untested cases**: Whether this check depends on `data_access` or `supplier_tier` (not determined here).

**Checks C and E**  
- **No evidence**: These checks were not inspected in this trajectory. Their applicability conditions remain untested.

---

#### Procedure for Applying Rules and Submitting Reports
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply inferred rules**:  
   - **Check D**: If `settlement_channel == "platform"`, inspect it.  
   - **Check F**: If `onsite_service == true`, inspect it.  
   - **Checks A and B**: No attribute-based rule confirmed; inspect if required by policy (but unresolved in this data).  
   - **Checks C and E**: No evidence for conditions; inspect only if other rules or policy require it.  
3. **Collect findings and evidence IDs** from successful inspections.  
4. **Submit report**:  
   - Include only applicable checks (based on observed conditions).  
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.  

---

#### Notes on Limitations
- **Unresolved conditions**: Rules for Checks A, B, C, and E depend on attributes not confirmed by this trajectory.  
- **Single example caveat**: These rules are provisional and require validation across multiple applications.  
- **Evidence IDs**: Use the returned `evidence_id` from inspections (e.g., `V1` for Check D in R09).  

**Cited Trajectory**: R09 (steps 1–5).
