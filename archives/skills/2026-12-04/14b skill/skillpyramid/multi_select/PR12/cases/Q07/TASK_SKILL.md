# Supplier Application Check Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) are applicable for a supplier application based on the five public attributes and historical conditional rules.

## Possible Strategies
1. Evaluate each check against the application's attributes using conditional rules from historical data
2. Prioritize checks with confirmed attribute dependencies (e.g., Check C for direct settlement)
3. For unresolved cases, inspect tentatively based on patterns (e.g., Check B for onsite_service=true)

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: Framework for conditional check evaluation based on public attributes
- **multi-select-pr12-r09**: Check D applies when settlement_channel=platform, Check E applies when data_access≠none
- **multi-select-pr12-r14**: Check A applies when data_access=personal, Check B applies when data_access=personal, Check F applies when onsite_service=true
- **multi-select-pr12-r19**: Check C applies when settlement_channel=direct, Check E does not apply when data_access=none
- **multi-select-pr12-r01**: Check B applies when onsite_service=true, Check D applies when settlement_channel=platform, Check E applies when data_access=anonymous/personal

## Execution Checklist
1. **Attribute Evaluation**:
   - settlement_channel = direct → Check C required
   - onsite_service = true → Check F required
   - data_access = none → Check E not required
   - settlement_region = domestic → No direct check dependency
   - supplier_tier = standard → No confirmed check dependency

2. **Conditional Check Selection**:
   - Inspect Check C (Direct settlement documents) for settlement_channel=direct
   - Inspect Check F (Onsite staff credentials) for onsite_service=true
   - Consider Check B (Account ownership) tentatively for onsite_service=true
   - Skip Check D (Platform payment) for settlement_channel=direct
   - Skip Check E (Data terms) for data_access=none
   - Skip Check A (Entity identity) due to no confirmed attribute dependency

3. **Inspection Workflow**:
   - Call `inspect("P1", "C")` for direct settlement documents
   - Call `inspect("P1", "F")` for onsite staff credentials
   - Call `inspect("P1", "B")` tentatively for account ownership

4. **Report Compilation**:
   - Include findings from C, F, and B
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`

## Cautions
- Avoid assuming always/never rules for untested attributes (e.g., Check A/B may depend on unobserved factors)
- Respect the 12-call budget limit including submission
- Use exact check IDs (A-F) and finding enums from the tool definition
- For unresolved cases (e.g., Check A), inspect tentatively but avoid overcommitting to rules from single trajectories

Current observations and environment feedback always override this skill.