---
name: multi-select-pr03-r19
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules
Based on **trajectory R19**, here are the inferred conditions for each check:

1. **Check A: Entity identity**  
   - **Applicable when**: `supplier_tier` is **premium**.  
   - **Observation**: In R19, `supplier_tier` was "premium", and the check was applied with **reward 1** (indicating applicability). The finding was "consistent".

2. **Check B: Account ownership**  
   - **Applicable always** (no attribute dependency).  
   - **Observation**: The check was applied in R19 with **reward 1**, despite no explicit attribute linking it. The finding was "account_owner_mismatch".

3. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel` is **direct** **and** `settlement_region` is **overseas**.  
   - **Observation**: In R19, `settlement_channel` was "direct" and `settlement_region` was "domestic", but the check was applied with **reward 0** (inapplicable). This suggests the check only applies when both conditions are met.

4. **Check D: Platform payment authorization**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R19, `settlement_channel` was "direct", and the check was applied with **reward 0** (inapplicable).

5. **Check E: Data processing terms**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Observation**: In R19, `data_access` was "personal", and the check was applied with **reward 1** (applicable). The finding was "consistent".

6. **Check F: Onsite staff credentials**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R19, `onsite_service` was **false**, and the check was applied with **reward 0** (inapplicable).

---

#### Unresolved Cases
- **Check B** lacks explicit attribute dependencies, but its applicability is inferred from being applied in R19. Further data is needed to confirm if it is always required.
- **Check C** requires confirmation of the combined condition (`settlement_channel` = "direct" **and** `settlement_region` = "overseas") via additional trajectories.

---

#### Procedure
For a new application:
1. **Check A**: If `supplier_tier` is **premium**, inspect.
2. **Check B**: Always inspect.
3. **Check C**: Inspect only if `settlement_channel` = "direct" **and** `settlement_region` = "overseas".
4. **Check D**: Inspect only if `settlement_channel` = "platform".
5. **Check E**: Inspect if `data_access` = "personal".
6. **Check F**: Inspect only if `onsite_service` = **true**.

Include findings and evidence IDs from successful inspections in the report. Use `request_changes` if any applicable check has a defective finding (e.g., "account_owner_mismatch"). Submit only applicable checks.

---

#### Cited Evidence
- **R19** (trajectory ID):  
  - Step 2: Check E applied with reward 1 (data_access = "personal").  
  - Step 3: Check B applied with reward 1 (always required).  
  - Step 5: Check C applied with reward 0 (settlement_region = "domestic").  
  - Step 6: Check D applied with reward 0 (settlement_channel = "direct").  
  - Step 1: Check F applied with reward 0 (onsite_service = false).
