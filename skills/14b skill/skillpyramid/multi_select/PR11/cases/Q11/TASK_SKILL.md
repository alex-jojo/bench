# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks (A-F) are applicable to a supplier application based on its public attributes and submit a review report with findings.

## Possible Strategies
1. Map each check to its required attributes using the organizational policy
2. Evaluate attribute values against check requirements
3. Execute applicable checks using the inspect tool
4. Compile findings and make a final decision

## Retrieved Lessons
- From supplier-review-policy-based-on-public-attributes: Each check is a Boolean function of at most two public attributes
- From multi-select-pr11-r15: Anonymous data access and overseas settlement region require specific checks
- From multi-select-pr11-r07: Standard supplier tier may influence check requirements

## Execution Checklist
1. Identify applicable checks based on public attributes:
   - **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**
   - **Check E (Data processing terms)** applies when `data_access` is **anonymous** or **personal** (i.e., not **none**)
   - **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**
   - **Check A (Entity identity)** and **Check B (Account ownership)**: No clear attribute dependency confirmed; apply if no conflicting evidence exists
   - **Check D (Platform payment authorization)** applies when `settlement_channel` is **platform**

2. For each applicable check:
   - Call `inspect(application_id, check_id)`
   - Record the finding and evidence_id from the response

3. Compile findings into a report:
   - If any finding is defective (e.g., `"direct_settlement_material_invalid"`, `"data_terms_missing"`), set decision to `"request_changes"`
   - If all findings are consistent, set decision to `"approve"`

4. Submit the report using `submit_report` with all applicable checks and the final decision

## Cautions
- Never assume check applicability based on check names alone
- Always validate against actual attribute values
- Ensure all applicable checks are inspected even if defects are found
- Use the exact check_ids (A-F) and finding enums from the tool definitions

Current observations and environment feedback always override this skill.