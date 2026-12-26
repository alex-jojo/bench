

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is evaluated based on the application's attributes:  
- **settlement_region** (domestic/overseas)  
- **settlement_channel** (direct/platform)  
- **data_access** (none/anonymous/personal)  
- **onsite_service** (true/false)  
- **supplier_tier** (standard/premium)  

---

#### **Check A: Entity Identity**  
- **Always required**.  
- **No attributes** determine applicability.  
- **Example**: All trajectories (e.g., R01, R02) show `check A` is always performed and rewarded `1`.  

---

#### **Check B: Account Ownership**  
- **Always required**.  
- **No attributes** determine applicability.  
- **Example**: All trajectories (e.g., R01, R02) show `check B` is always performed and rewarded `1`.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicable if** `settlement_channel == "direct"`.  
- **Counterexample**: R05 shows `settlement_channel == "platform"` and `check C` was rewarded `1`, but this may be an outlier or due to unobserved factors.  
- **Example**: In R01, R03, and R08, `check C` was rewarded `1` when `settlement_channel == "direct"`.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicable if** `settlement_channel == "platform"` **OR** `onsite_service == true`.  
- **Example**:  
  - R02: `settlement_channel == "platform"` → rewarded `1`.  
  - R08: `onsite_service == true` → rewarded `1`.  
- **Counterexample**: R01: `settlement_channel == "direct"` and `onsite_service == false` → rewarded `0`.  

---

#### **Check E: Data Processing Terms**  
- **Applicable if** `data_access != "none"` (i.e., `data_access == "anonymous"` or `personal`).  
- **Example**:  
  - R01: `data_access == "personal"` → rewarded `1`.  
  - R15: `data_access == "none"` → rewarded `0`.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicable if** `onsite_service == true`.  
- **Example**:  
  - R05: `onsite_service == true` → rewarded `1`.  
  - R01: `onsite_service == false` → rewarded `0`.  

---

#### **Procedure for Applying the Rules**  
1. **Inspect all checks** whose applicability is determined by the rules above.  
2. **Use `inspect()`** for each applicable check, recording `finding` and `evidence_id`.  
3. **Submit a report** with:  
   - All applicable checks (with `finding` and `evidence_id`).  
   - **Decision**:  
     - `approve` if all applicable checks have `finding == "consistent"`.  
     - `request_changes` if any applicable check has a defective finding (e.g., `direct_settlement_material_invalid`, `account_owner_mismatch`).  

---

#### **Unresolved Cases**  
- **Check C**: Contradictory evidence in R05 (platform + personal access → rewarded `1`) and R16 (platform + personal access → rewarded `0`).  
- **Check D**: Possible dependency on `supplier_tier` or other unobserved attributes in R05/R16.  

**Note**: Rules are derived from the most consistent patterns in the data, but unresolved cases should be flagged for further review.