---
name: multi-select-pr08-r12
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

**Observed Conditions from Trajectory R12 (Application P1):**  
- **settlement_region**: overseas  
- **settlement_channel**: direct  
- **data_access**: anonymous  
- **onsite_service**: false  
- **supplier_tier**: premium  

---

#### **Applicable Check Rules**  
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Reward = 1 (applies).  
   - **Evidence**: `settlement_channel` is "direct" in this case.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Observation**: Reward = 1 (applies).  
   - **Evidence**: `data_access` is "anonymous", and the check passed.  

3. **Check A (Entity identity)**  
   - **Applies when**: **Unresolved**.  
   - **Observation**: Reward = 1 (applies), but no attributes directly link to this check.  
   - **Evidence**: No clear dependency on public attributes (e.g., `supplier_name` matches credential, but this is material-specific, not policy-driven).  

---

#### **Untested Checks**  
- **Check B (Account ownership)**: No inspection in this trajectory.  
- **Check D (Platform payment authorization)**: Not triggered (settlement_channel is "direct", not "platform").  
- **Check F (Onsite staff credentials)**: `onsite_service` is false, so likely inapplicable, but **untested**.  

---

#### **Policy Constraints**  
- Each check depends on **at most two attributes**, but **no evidence** of multi-attribute rules in this case.  
- **Unresolved cases**:  
  - Check A’s dependency on attributes (e.g., `supplier_tier` or `supplier_name`) is unclear.  
  - Check F’s applicability when `onsite_service` is false (e.g., may require `supplier_tier == "premium"`? No data).  

---

#### **Procedure for Future Applications**  
1. **Inspect Check C** if `settlement_channel == "direct"`.  
2. **Inspect Check E** if `data_access` is "anonymous" or "personal".  
3. **Inspect Check A** if entity identity verification is required (policy unclear; proceed if no evidence of inapplicability).  
4. **Skip Check D** if `settlement_channel` is not "platform".  
5. **Inspect Check F** only if `onsite_service` is true (no evidence here).  
6. **Submit report** with findings for applicable checks. Use `request_changes` if any finding is "defective".  

**Caveat**: This skill is provisional. A single example cannot confirm universal rules (e.g., Check A may always apply or depend on other attributes). Further data is needed to resolve ambiguities.  

**Trajectory Reference**: R12 (Steps 1–3, Evidence IDs V1, V2, V3).
