---
name: multi-select-pr06-r11
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R11**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R11, `settlement_channel` was `"platform"`, and the first inspection of **D** earned a reward of `1`, indicating applicability.  
   - **Evidence**: `observation.evidence_id = "V1"`.

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R11, `data_access` was `"personal"`, and the first inspection of **E** earned a reward of `1`.  
   - **Evidence**: `observation.evidence_id = "V2"`.

3. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R11, `onsite_service` was `true`, and the first inspection of **F** earned a reward of `1`.  
   - **Evidence**: `observation.evidence_id = "V3"`.

4. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier == "premium"` (tentative, unconfirmed)  
   - **Observation**: In R11, `supplier_tier` was `"premium"`, and the first inspection of **B** earned a reward of `1`.  
   - **Uncertainty**: No other examples confirm this rule. Alternative explanations (e.g., always required) are preserved.  
   - **Evidence**: `observation.evidence_id = "V4"`.

5. **Check A (Entity Identity)**  
   - **Applies when**: ? (No clear attribute link)  
   - **Observation**: In R11, the first inspection of **A** earned a reward of `1`, but no public attribute directly explains this.  
   - **Uncertainty**: Could be always required or tied to unobserved conditions.  
   - **Evidence**: `observation.evidence_id = "V5"`.

6. **Check C (Direct Settlement Documents)**  
   - **Untested**: Not inspected in R11, though `settlement_region == "overseas"` (a potential condition).  
   - **Observation**: No evidence of applicability or inapplicability.  
   - **Uncertainty**: May apply under other conditions (e.g., `settlement_region == "domestic"` or `settlement_channel == "direct"`).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **D**, **E**, and **F**, inspect if their respective attributes match (`settlement_channel == "platform"`, `data_access == "personal"`, `onsite_service == true`).  
   - For **B**, tentatively inspect if `supplier_tier == "premium"`.  
   - For **A**, inspect unconditionally (but note uncertainty).  
   - Skip **C** unless `settlement_region` or `settlement_channel` changes.

2. **Report findings**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - If **B** or **A** show defects (e.g., `account_owner_mismatch`), submit `request_changes`.  
   - Use `submit_report` after inspecting all applicable checks.

---

#### **Unresolved Cases**
- **Check A**: No attribute link confirmed.  
- **Check B**: Rule uncertain (depends on `supplier_tier` or always required?).  
- **Check C**: No evidence of applicability in this trajectory.  

**Cited Trajectory**: R11 (steps 1–6).  
**Policy Constraints**: Each check depends on at most two attributes; no assumptions beyond observed data.
