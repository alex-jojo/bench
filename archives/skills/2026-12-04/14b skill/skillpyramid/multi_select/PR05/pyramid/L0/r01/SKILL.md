---
name: multi-select-pr05-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R01):**

1. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In trajectory R01, the application had `settlement_channel: platform`, and check D was successfully inspected with a reward of 1. This establishes a direct link between `settlement_channel` and check D's applicability.  
   - **Untested Possibility:** Could check D also apply for `settlement_channel: direct`? (No evidence to confirm or rule out.)  

2. **Check B (Account ownership)**  
   - **Applies when:** Unknown (only one inspection in trajectory R01).  
   - **Observation:** Check B was inspected in R01, but no attributes directly correlate to its trigger (e.g., `supplier_tier: premium` or `data_access: none`). No evidence rules out other conditions.  
   - **Untested Possibility:** May depend on `supplier_tier` or `data_access` (speculative).  

3. **Check A (Entity identity)**  
   - **Applies when:** Always required?  
   - **Observation:** Check A was inspected in R01, but the attributes (`supplier_name: S1`) do not map to the policy’s requirement of relying on up to two of the five public attributes. No evidence rules out this possibility.  
   - **Untested Possibility:** May depend on `supplier_name` matching `credential_name` (not a public attribute).  

4. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R01, `onsite_service: false`, and check F was **not** inspected. This aligns with the rule that checks are skipped when conditions are not met.  
   - **Evidence Rules Out:** Check F is not required when `onsite_service: false`.  

5. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R01, `settlement_channel: platform`, and check C was **not** inspected. This supports the hypothesis that check C is tied to `settlement_channel: direct`.  
   - **Untested Possibility:** Could check C apply for `settlement_region: overseas`? (No evidence.)  

6. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **anonymous** or **personal**.  
   - **Observation:** In R01, `data_access: none`, and check E was **not** inspected. This supports the hypothesis that check E is skipped when `data_access: none`.  
   - **Untested Possibility:** May also apply for `data_access: anonymous` or `personal` (speculative).  

---

### Procedure for Applying Rules  
1. **Identify attributes** from the application (e.g., `settlement_channel`, `onsite_service`, `data_access`).  
2. **Trigger checks** based on the above rules:  
   - If `settlement_channel: platform`, inspect **D**.  
   - If `settlement_channel: direct`, inspect **C**.  
   - If `data_access: anonymous` or `personal`, inspect **E**.  
   - If `onsite_service: true`, inspect **F**.  
   - Check **A** and **B** are unresolved; inspect them if no other evidence rules them out.  
3. **Submit a report** with findings for all applicable checks. Use `request_changes` if any finding is defective.  

---

### Notes on Limitations  
- **Unresolved Conditions:** Rules for checks A and B are not confirmed due to limited data.  
- **Single Example Constraint:** No always/never rules can be definitively established from this trajectory alone.  
- **Evidence IDs:** Use the returned `evidence_id` from inspections (e.g., `V1` for check D in R01).  

**Cited Trajectory:** R01 (steps 1–4).
