# Supplier Application Review Check Applicability Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six possible checks (A-F) are applicable to the current supplier application based on its public attributes, then inspect and report on them.

## Possible Strategies
1. Map each check to its relevant attributes using the organization's fixed policy
2. Evaluate applicability based on the current application's profile attributes
3. Inspect only applicable checks to conserve tool calls
4. Submit a report with findings and a decision based on inspection results

## Retrieved Lessons
- supplier-review-check-applicability-policy: Each check is a Boolean function of at most two public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
- multi-select-pr01-r11: Platform settlement_channel requires inspection of Platform payment authorization (check D)
- multi-select-pr01-r17: Data_access of "none" may render Data processing terms (check E) inapplicable

## Execution Checklist
1. Evaluate check applicability based on the five public attributes:
   - Check D (Platform payment authorization) applies when settlement_channel is platform
   - Check A (Entity identity) applies when settlement_region is domestic
   - Check E (Data processing terms) may not apply when data_access is none
   - Other checks (B, C, F) are not applicable based on the current profile attributes

2. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from the response

3. Compile findings into a report:
   - If any applicable check has a defective finding, use decision: request_changes
   - If all applicable checks are consistent, use decision: approve

4. Submit the report using submit_report with:
   - application_id from the current application
   - checks array with exactly the applicable checks and their findings/evidence
   - decision based on inspection results

## Cautions
- Never assume a check applies based on its name; strictly follow attribute-based logic
- Do not inspect checks that are not applicable to save tool calls
- If data_access is "none", Data processing terms (check E) may not be required
- Always verify platform settlement_channel requires check D
- The final decision depends only on findings of applicable checks

Current observations and environment feedback always override this skill.