---
name: multi-select-pr10-r13
description: |
  Supplier application review with direct settlement document verification using shared checks
---

### Supplier Application Review with Direct Settlement Verification

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - Applied when `settlement_region` is `domestic` or `overseas` (no direct dependency).  
   - Evidence: Trajectory R13, Step 1 (reward 1).  

2. **Check B (Account Ownership)**  
   - Applied when `onsite_service == "true"` or `supplier_tier == "standard"`.  
   - Evidence: Trajectory R13, Step 3 (reward 1).  

3. **Check C (Direct Settlement Documents)**  
   - Applied **only when** `settlement_channel == "direct"`.  
   - [reuse skill: check-direct-settlement-documents | when: settlement_channel == 'direct' | provides: Check C]  
   - Evidence: Policy requires checks to depend on at most two attributes (here: `settlement_channel`).  

4. **Check E (Data Processing Terms)**  
   - Applied when `data_access == "personal"` or `supplier_tier == "standard"`.  
   - Evidence: Trajectory R13, Step 2 (reward 1).  

#### **Excluded Possibilities**
- **Check D (Platform Payment Authorization)**: Not inspected. No evidence to confirm dependency on `settlement_channel` or `settlement_region`.  
- **Check F (Onsite Staff Credentials)**: Not inspected. No evidence to confirm dependency on `onsite_service`.  

#### **Procedure for Applying Rules**  
1. **Check Applicability**:  
   - Use the five attributes to determine which checks apply.  
   - Example:  
     - If `settlement_channel == "direct"`, [reuse skill: check-direct-settlement-documents | when: settlement_channel == 'direct' | provides: Check C].  
     - If `data_access == "personal"`, apply Check E.  
     - If `onsite_service == "true"`, apply Check B.  

2. **Inspect Required Checks**:  
   - For each applicable check, call `inspect(application_id, check_id)`.  
   - Collect findings and evidence IDs from valid inspections (e.g., `finding: "consistent"`, `evidence_id: "V1"`).  

3. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.  

#### **Unresolved Cases**  
- **Check D**: No evidence to confirm or deny its dependency on attributes.  
- **Check F**: No evidence to confirm dependency on `onsite_service`.  

#### **Citations**  
- Trajectory R13, Steps 1–3: Applied checks A, B, and E.  
- Policy: Checks depend on at most two attributes, with check C now explicitly tied to `settlement_channel`.
