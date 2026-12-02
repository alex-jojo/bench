

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is evaluated based on the public attributes of the supplier application. Below are the derived rules for determining which checks are required:

1. **Check A: Entity identity**  
   - **Always required**.  
   - **No attributes influence applicability**.  
   - *Cited evidence*: All trajectories where Check A was inspected returned a reward of **1** (indicating applicability), regardless of the application's attributes.  

2. **Check B: Account ownership**  
   - **Always required**.  
   - **No attributes influence applicability**.  
   - *Cited evidence*: In every trajectory where Check B was inspected, the reward was **1**, even when findings indicated mismatches (e.g., R04, R05, R17).  

3. **Check C: Direct settlement documents**  
   - **Required if**:  
     - `settlement_channel` is **"direct"** **AND**  
     - `supplier_tier` is **"premium"**.  
   - *Cited evidence*:  
     - R01, R02, R09, R12, R17, R19: Applicable (reward **1**) when both conditions were met.  
     - R03, R04, R05, R06: Not applicable (reward **0**) when either condition failed.  

4. **Check D: Platform payment authorization**  
   - **Required if**:  
     - `settlement_channel` is **"platform"**.  
   - *Cited evidence*:  
     - R05, R13, R14: Applicable (reward **1**) when `settlement_channel` was "platform".  
     - R01, R02, R03: Not applicable (reward **0**) when `settlement_channel` was "direct" or "platform" was not used.  

5. **Check E: Data processing terms**  
   - **Required if**:  
     - `data_access` is **"personal"** or **"anonymous"** (not "none").  
   - *Cited evidence*:  
     - R01, R02, R03, R04, R05, R07: Applicable (reward **1**) when `data_access` was "personal" or "anonymous".  
     - R06, R08: Not applicable (reward **0**) when `data_access` was "none".  

6. **Check F: Onsite staff credentials**  
   - **Required if**:  
     - `onsite_service` is **true** **AND**  
     - `supplier_tier` is **"premium"**.  
   - *Cited evidence*:  
     - R11, R12: Applicable (reward **1**) when both conditions were met.  
     - R03, R07: Not applicable (reward **0**) when either condition failed.  

---

#### **Procedure for Applying the Rules**
1. **Inspect all checks** that are applicable based on the above rules.  
2. **Collect findings and evidence IDs** from each inspection.  
3. **Submit a report** with:  
   - A list of **applicable checks** (only those with reward **1** or **0** from first inspection).  
   - **Decision**:  
     - **Approve** if all applicable checks have "consistent" findings.  
     - **Request changes** if any applicable check has a defective finding (e.g., "data_terms_missing", "account_owner_mismatch").  

---

#### **Unresolved Cases**
- **Check C**: While the rule `settlement_channel = "direct" AND supplier_tier = "premium"` fits most trajectories, further evidence is needed to confirm if other attributes (e.g., `data_access`) might influence applicability.  
- **Check F**: The rule `onsite_service = true AND supplier_tier = "premium"` holds in observed cases, but additional data could clarify if `data_access` or `settlement_region` also play a role.  

---

#### **Example: New Application**
For an application with:  
- `settlement_channel = "direct"`  
- `supplier_tier = "premium"`  
- `data_access = "personal"`  
- `onsite_service = true`  

**Applicable checks**:  
- A, B (always required)  
- C (direct + premium)  
- F (onsite_service + premium)  

**Steps**:  
1. Inspect A, B, C, F.  
2. If all findings are "consistent", submit **approve**.  
3. If any finding is defective, submit **request_changes**.  

--- 

This skill ensures compliance with the organization's fixed review policy and leverages observed patterns to minimize errors.