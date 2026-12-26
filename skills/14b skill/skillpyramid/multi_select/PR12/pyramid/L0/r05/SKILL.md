---
name: multi-select-pr12-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed from Trajectory R05)**

1. **Check A (Entity identity)**  
   - **Applicable**: When `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
   - **Observation**: In R05, the check was applicable with these attributes.  
   - **Unresolved**: No other trajectories confirm this rule; could be a coincidence or part of a broader pattern.

2. **Check B (Account ownership)**  
   - **Applicable**: When `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R05, `data_access` was "anonymous," and the check was applicable.  
   - **Unresolved**: No evidence rules out this condition, but further testing is needed to confirm.

3. **Check E (Data processing terms)**  
   - **Applicable**: When `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R05, `data_access` was "anonymous," and the check was applicable.  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., premium), but no evidence supports this.

#### **Untested Checks (No Observations in R05)**  
- **Check C (Direct settlement documents)**: No inspection performed.  
- **Check D (Platform payment authorization)**: No inspection performed.  
- **Check F (Onsite staff credentials)**: `onsite_service` was **false**, but applicability is unknown.  

#### **Procedure for Future Applications**  
1. **Inspect Check A** if `settlement_region` is **overseas** and `settlement_channel` is **platform**.  
2. **Inspect Check B** if `data_access` is **not "none"**.  
3. **Inspect Check E** if `data_access` is **not "none"**.  
4. **Skip untested checks** (C, D, F) unless new evidence emerges.  
5. **Submit report** with findings and decide:  
   - **Approve** only if all applicable checks are **"consistent"**.  
   - **Request changes** if any applicable check is **defective** (e.g., "subject_identity_mismatch").  

#### **Notes**  
- **Unresolved Cases**: Rules for Check A, C, D, F are not confirmed. A single example cannot establish always/never rules.  
- **Evidence**: Rely on `evidence_id` from successful inspections (e.g., "V1" for Check A in R05).  
- **Budget**: Use ≤12 calls; prioritize checks with confirmed applicability.  

---  
**Cited Trajectory**: R05 (steps 1–4).  
**Unresolved Conditions**: Check A's dependency on `settlement_region` and `settlement_channel` is unverified; Check B and E's dependency on `data_access` is plausible but requires further testing.
