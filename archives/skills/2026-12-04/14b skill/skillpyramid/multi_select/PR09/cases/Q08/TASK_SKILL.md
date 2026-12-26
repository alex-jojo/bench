# Supplier Application Check Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six standard supplier application checks (A-F) are required for a given application by evaluating public attributes and applying attribute-specific rules.

## Possible Strategies
Use public attributes to determine check requirements:
1. Check A (Entity identity): Always required
2. Check B (Account ownership): Required when `supplier_tier` is premium or `data_access` is personal
3. Check C (Direct settlement documents): Required when `settlement_channel` is direct
4. Check D (Platform payment authorization): Required when `settlement_channel` is platform
5. Check E (Data processing terms): Required when `data_access` is personal or anonymous
6. Check F (Onsite staff credentials): Required when `onsite_service` is true

## Retrieved Lessons
- conditional-check-application-based-on-public-attributes: Provides foundation for attribute-based check selection
- conditional-check-applicability-rules: Contains logic for determining check requirements based on attributes
- multi-select-pr09-r06: Confirms Check D is required for platform settlement channel
- multi-select-pr09-r07: Confirms Check E is not required when data_access is none
- multi-select-pr09-r09: Confirms Check C is required for direct settlement channel
- multi-select-pr09-r05: Suggests Check B may be required for premium tiers

## Execution Checklist
1. **Evaluate attributes**:
   - `settlement_channel` is platform → Check D required
   - `data_access` is personal → Check E required
   - `supplier_tier` is premium → Check B required
   - Check A is always required

2. **Inspect applicable checks**:
   - Call `inspect("P1", "A")` for Entity identity
   - Call `inspect("P1", "B")` for Account ownership
   - Call `inspect("P1", "D")` for Platform payment authorization
   - Call `inspect("P1", "E")` for Data processing terms

3. **Compile findings**:
   - Use returned `finding` and `evidence_id` for each check
   - Include only checks with confirmed applicability (reward = 1)

4. **Submit report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`
   - Use `request_changes` if any finding is defective

## Cautions
- Always validate attribute-based rules across multiple applications
- Unresolved check conditions (e.g., Check B) require explicit testing
- Material validity does not override applicability; defective findings still require inclusion
- Ensure all applicable checks are included in the report
- Reserve one call for final submission

Current observations and environment feedback always override this skill.