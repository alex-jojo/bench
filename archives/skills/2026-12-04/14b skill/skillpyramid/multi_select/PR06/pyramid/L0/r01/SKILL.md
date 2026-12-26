---
name: multi-select-pr06-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Check Applicability Rules**
Based on the trajectory **R01**, the following provisional rules are established:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R01, `settlement_channel` was "direct", and the check was required (reward = 1). No evidence suggests this check is needed for "platform" channels.  
   - **Evidence**: Step 1, `observation.reward = 1` for check C.

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R01, `onsite_service` was true, and the check was required (reward = 1). The finding was defective (`onsite_qualification_invalid`), but the check was still applicable.  
   - **Evidence**: Step 3, `observation.reward = 1` for check F.

---

#### **Unresolved Conditions**
The following checks were performed in R01 but their conditions cannot be determined from this single example:

- **Check A (Entity identity)**:  
  - **Observed**: Applied (reward = 1) in R01.  
  - **Unresolved**: No attributes directly link to this check (e.g., supplier name vs. credential name). Requires more data to determine if it depends on `supplier_tier`, `data_access`, or other attributes.

- **Check B (Account ownership)**:  
  - **Observed**: Applied (reward = 1) in R01.  
  - **Unresolved**: No attributes (e.g., entity IDs) are defined in the public task context to infer its condition.

- **Check D (Platform payment authorization)**:  
  - **Not inspected** in R01. No evidence to determine applicability.

- **Check E (Data processing terms)**:  
  - **Not inspected** in R01. No evidence to determine applicability.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **check C**, inspect if `settlement_channel` is "direct".  
   - For **check F**, inspect if `onsite_service` is true.  
   - For other checks (A, B, D, E), inspect if additional evidence or rules are available (requires further trajectories).

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and F in this case).  
   - If any finding is defective (e.g., F’s `onsite_qualification_invalid`), set `decision` to `request_changes`.  
   - Use the returned `evidence_id` and `finding` from each inspection.

---

#### **Limitations**
- **Single-trajectory constraints**: No rules can be generalized as "always" or "never" required without additional examples.  
- **Unresolved checks**: A, B, D, E require further data to define their conditions.  
- **No evidence for material validity**: This trajectory does not clarify if checks depend on `data_access` (e.g., anonymous vs. personal) or `supplier_tier` (standard vs. premium).  

**Cite**: Trajectory R01, steps 1–5.
