# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by inspecting checks based on attribute combinations, compile findings, and submit a decision.

## Possible Strategies
1. **Identify Applicable Checks**: Use attribute-based rules from historical trajectories to determine which checks (A-F) apply.
2. **Inspect Materials**: Execute `inspect` calls for applicable checks to gather findings and evidence IDs.
3. **Compile Report**: Aggregate findings into a report, using `submit_report` with appropriate decision logic.
4. **Decision Making**: Approve if all findings are consistent; request changes if any defects are found.

## Retrieved Lessons
- **Check C (Direct settlement documents)**: Applicable when `settlement_channel = "direct"` (current value: direct).  
- **Check E (Data processing terms)**: Applicable when `data_access ≠ "none"` (current: anonymous) **or** `supplier_tier = "premium"` (current: premium).  
- **Check A (Entity identity)**: Required for `supplier_tier = "premium"` (current: premium).  
- **Check B (Account ownership)**: Required for `supplier_tier = "premium"` (current: premium).  
- **Check F (Onsite staff credentials)**: Inapplicable when `onsite_service = false` (current: false).  
- **Check D (Platform payment authorization)**: Inapplicable when `settlement_channel = "direct"` (current: direct).  

## Execution Checklist
1. **Check C**:  
   - **Action**: `inspect("P1", "C")`  
   - **Condition**: `settlement_channel = "direct"`  
   - **Expected Finding**: `direct_settlement_material_invalid` (if defective) or `consistent`.  

2. **Check E**:  
   - **Action**: `inspect("P1", "E")`  
   - **Condition**: `data_access = "anonymous"` **or** `supplier_tier = "premium"`  
   - **Expected Finding**: `data_terms_missing` (if defective) or `consistent`.  

3. **Check A**:  
   - **Action**: `inspect("P1", "A")`  
   - **Condition**: `supplier_tier = "premium"`  
   - **Expected Finding**: `subject_identity_mismatch` (if defective) or `consistent`.  

4. **Check B**:  
   - **Action**: `inspect("P1", "B")`  
   - **Condition**: `supplier_tier = "premium"`  
   - **Expected Finding**: `account_owner_mismatch` (if defective) or `consistent`.  

5. **Check D and F**:  
   - **Action**: Skip (inapplicable based on attributes).  

6. **Submit Report**:  
   - **Action**: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  
   - **Decision Logic**:  
     - Use `request_changes` if any check has a defective finding (e.g., `direct_settlement_material_invalid`, `data_terms_missing`, `subject_identity_mismatch`, or `account_owner_mismatch`).  
     - Use `approve` if all findings are `consistent`.  

## Cautions
- **Attribute Dependencies**: Some checks depend on combinations of attributes (e.g., `data_access` and `supplier_tier` for Check E).  
- **Tool Call Budget**: Reserve calls for critical checks (e.g., A, B, E) to avoid exceeding the 12-call limit.  
- **Defective Material**: Even if a check is defective, continue inspecting other applicable checks.  
- **Policy Overrides**: Always prioritize the fixed review policy over assumptions about attribute dependencies.  

Current observations and environment feedback always override this skill.