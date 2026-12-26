---
name: multi-select-pr12-r09
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules (Based on Trajectory R09)**  
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R09, `settlement_channel` was "platform," and the check passed (`reward=1`). No other attributes (e.g., `data_access`) were explicitly tied to this check in this case.  
   - **Unresolved**: Whether other attributes (e.g., `data_access`) might also influence this check.  

2. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R09, `supplier_tier` was "premium," and the check passed (`reward=1`).  
   - **Unresolved**: Whether this check might also depend on `settlement_region` or other attributes.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: In R09, `data_access` was "anonymous," and the check passed (`reward=1`).  
   - **Unresolved**: Whether this rule applies to `data_access == "personal"` or if other attributes (e.g., `supplier_tier`) might also influence it.  

4. **Check B (Account ownership)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R09, `onsite_service` was `true`, and the check passed (`reward=1`).  
   - **Unresolved**: Whether this check might also depend on `settlement_region` or `supplier_tier`.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether checks A, B, or E apply when their inferred attributes differ (e.g., `supplier_tier == "standard"`, `onsite_service == false`, or `data_access == "none"`).  
  - Whether checks depend on combinations of attributes (e.g., `settlement_channel == "platform"` **and** `data_access == "personal"` for Check D).  

- **Ruled Out**:  
  - No evidence in this trajectory suggests that checks A, B, D, or E depend on `settlement_region` (which was "domestic" in R09).  
  - No evidence of checks depending on `supplier_tier` in combination with other attributes (e.g., `supplier_tier == "premium"` and `settlement_channel == "direct"`).  

---

#### **Procedure for Applying Rules**  
1. **For each check**, evaluate the application’s attributes against the inferred rules.  
2. **Inspect only applicable checks** (e.g., Check D if `settlement_channel == "platform"`).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**: Use `approve` if all applicable checks are "consistent"; use `request_changes` if any finding is defective.  

**Example for R09**:  
- Applicable checks: D (platform), A (premium tier), E (anonymous data access), B (onsite service).  
- Report: Include all four checks with their findings and evidence IDs.  
- Decision: `approve` (all findings were "consistent").  

**Note**: This skill is provisional and requires validation with additional trajectories.
