---
name: multi-select-pr05-r06
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R06)
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R06, the application had `settlement_channel: "platform"`, and the check was applied with a reward of 1.  
   - **Evidence**: `observation.evidence_id: "V4"` from step 4.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R06, the application had `data_access: "personal"`, and the check was applied with a reward of 1.  
   - **Evidence**: `observation.evidence_id: "V2"` from step 2.

3. **Check F (Onsite staff credentials)**  
   - **Unresolved**: The application had `onsite_service: true`, but the check was not inspected.  
   - **Possibility**: May apply when `onsite_service == true`, but this is untested.  
   - **Counterexample**: No evidence rules it out, but the check was omitted in this case.

4. **Check A (Entity identity)**  
   - **Unresolved**: The check was applied (reward 1), but no attributes directly correlate to its condition.  
   - **Possibility**: May be required regardless of attributes, but this contradicts the policy (must depend on at most two attributes).  

5. **Check B (Account ownership)**  
   - **Unresolved**: Applied (reward 1), but no attributes directly correlate to its condition.  
   - **Possibility**: May be required regardless of attributes, but this is unconfirmed.  

6. **Check C (Direct settlement documents)**  
   - **Unresolved**: Not inspected in this trajectory.  
   - **Possibility**: May apply when `settlement_channel == "direct"`, but this is untested.

---

#### Procedure for Future Applications
1. **Inspect checks based on attributes**:  
   - If `settlement_channel == "platform"`, inspect **Check D**.  
   - If `data_access == "personal"`, inspect **Check E**.  
   - If `onsite_service == true`, inspect **Check F** (tentatively).  

2. **Always inspect Checks A and B** (tentatively, due to lack of attribute correlation).  

3. **Submit report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; use `request_changes` if any finding is defective.  

#### Limitations
- **Unresolved conditions**: Rules for Checks A, B, and C are unconfirmed.  
- **Single example**: Cannot establish always/never rules.  
- **Alternative explanations**: Check F may depend on other attributes (e.g., `supplier_tier`).  

**Cite**: Trajectory R06 (steps 1–4) for confirmed rules.
