---
name: multi-select-pr07-r19
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the recorded trajectory (trajectory ID: **R19**, step 6), the following rules govern the applicability of checks for the supplier application. These rules are derived from the observed conditions and findings, with unresolved cases noted where evidence is limited.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required when `data_access` is **anonymous** and `onsite_service` is **true**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M1` and evidence ID `V5`.  
- **Unresolved**: No other trajectory data is available to confirm this rule universally.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required when `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M2` and evidence ID `V4`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Always required when `settlement_region` is **domestic** and `settlement_channel` is **direct**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M3` and evidence ID `V3`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Always required when `data_access` is **anonymous** and `supplier_tier` is **premium**.  
- **Evidence**: The check was inspected and found **data_terms_missing** (finding: "data_terms_missing") with material `M5` and evidence ID `V2`.  
- **Unresolved**: The check’s applicability is confirmed here, but the outcome (missing terms) is a material defect, not a rule about applicability.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Always required when `onsite_service` is **true** and `data_access` is **anonymous**.  
- **Evidence**: The check was inspected and found **consistent** (finding: "consistent") with material `M6` and evidence ID `V1`.  
- **Unresolved**: No other trajectory data confirms this rule.  

---

### Key Inferences  
- **Tested Possibility**: Check E is required when `data_access` is **anonymous** and `supplier_tier` is **premium** (confirmed in R19).  
- **Untested Possibility**: The applicability of checks A, B, C, and F may depend on combinations of attributes not fully explored in other trajectories.  
- **Unresolved**: The policy’s applicability rules for checks A, B, C, and F are based on a single trajectory (R19) and cannot be generalized without further evidence.  

---

### Procedure for Applying Rules  
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Check Applicability**: Apply the above rules to determine which checks are required.  
3. **Inspect Material**: For each applicable check, call `inspect(application_id, check_id)` and record findings and evidence IDs.  
4. **Submit Report**: Include all applicable checks, their findings, and evidence IDs. If any finding is defective (e.g., "data_terms_missing"), decide **request_changes**; otherwise, **approve**.  

**Note**: This skill is provisional and may require refinement with additional trajectories.
