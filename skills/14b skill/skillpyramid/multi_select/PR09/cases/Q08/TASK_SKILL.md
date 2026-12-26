# Supplier Application Review Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by conditionally applying checks based on public attributes (supplier_tier, data_access, settlement_channel, onsite_service, settlement_region) and submitting a structured report.

## Possible Strategies
1. Map checks A-F to their required attributes using observed rules
2. Evaluate each check's applicability using supplier profile data
3. Execute inspections for applicable checks
4. Compile findings into a structured report
5. Make final approval or request_changes decision

## Retrieved Lessons
- **supplier-application-review-abstract**: Attribute-based check applicability framework
- **multi-select-pr09-r02**: Premium tier and platform channel handling
- **multi-select-pr09-r05**: Personal data access and overseas settlement rules
- **multi-select-pr09-r12**: Conditional rules for data_access and supplier_tier
- **multi-select-pr09-r19**: Data_access and settlement_channel dependencies

## Execution Checklist
1. **Identify Application Attributes**:
   - `settlement_region`: overseas
   - `settlement_channel`: platform
   - `data_access`: personal
   - `onsite_service`: false
   - `supplier_tier`: premium

2. **Determine Applicable Checks**:
   - **Check A**: Entity identity (supplier_tier = premium)
   - **Check B**: Account ownership (data_access = personal + supplier_tier = premium)
   - **Check D**: Platform payment authorization (settlement_channel = platform)
   - **Check E**: Data processing terms (data_access = personal)

3. **Execute Inspections**:
   - Call `inspect(application_id, check_id)` for each applicable check (A, B, D, E)
   - Record `finding` and `evidence_id` from successful inspections

4. **Compile Findings**:
   - Aggregate all applicable checks with their findings and evidence IDs
   - Use `submit_report` with:
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`
     - `decision`: `approve` if all findings are consistent; `request_changes` if any finding is defective

5. **Submit Report**:
   - Ensure exactly 12 tool calls including submission
   - Do not assume check applicability based on check names (e.g., "platform" in Check D does not automatically imply applicability)

## Cautions
- Must strictly follow attribute-check mapping rules
- Cannot assume check applicability based on check names
- Must use exactly 12 tool calls including submission
- If any applicable check has a defective finding (e.g., "account_owner_mismatch"), submit `request_changes`
- Always validate against the current application's attributes, not assumptions from other trajectories

Current observations and environment feedback always override this skill.