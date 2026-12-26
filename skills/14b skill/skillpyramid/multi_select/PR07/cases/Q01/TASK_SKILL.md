# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on predefined checks and attributes.

## Possible Strategies
1. Identify applicable checks based on the supplier's profile attributes.
2. Use the `inspect` tool for each applicable check.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with findings and a decision based on inspection results.

## Retrieved Lessons
- **multi-select-pr07-r05**: Check A may apply when `settlement_region` is overseas.
- **multi-select-pr07-r16**: Check F applies when `onsite_service` is true.
- **multi-select-pr07-r17**: Check D applies when `settlement_channel` is platform, and Check E applies when `data_access` is not "none".
- **multi-select-pr07-r03**: Checks C and D are driven by `settlement_channel`, Check E by `data_access`, and Check F by `onsite_service`.
- **multi-select-pr07-r11**: Check A applies when the applicant's name matches the credential name, and Check B applies when there is a mismatch in entity IDs.

## Execution Checklist
1. **Identify applicable checks** based on the supplier's profile attributes:
   - **Check A (Entity identity)**: Apply if `settlement_region` is overseas.
   - **Check D (Platform payment authorization)**: Apply if `settlement_channel` is platform.
   - **Check E (Data processing terms)**: Apply if `data_access` is not "none".
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service` is true.
   - **Check B (Account ownership)**: Apply if `supplier_tier` is premium (not applicable in this case).
   - **Check C (Direct settlement documents)**: Apply if `settlement_channel` is direct (not applicable in this case).

2. **Inspect each applicable check** using the `inspect` function with the current application ID and check ID.

3. **Compile findings** from each inspection, including the finding and evidence ID.

4. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs.
   - If any finding is defective, set the decision to `request_changes`.
   - Otherwise, set the decision to `approve`.

## Cautions
- Ensure checks are mapped correctly to attributes based on evidence.
- Avoid assuming check applicability without evidence.
- Follow submission protocol strictly to avoid errors.

Current observations and environment feedback always override this skill.