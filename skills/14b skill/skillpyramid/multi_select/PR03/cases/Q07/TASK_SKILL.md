# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and report submission based on attribute-driven check applicability.

## Possible Strategies
1. Identify checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
2. Use inspect tool for each applicable check
3. Compile findings and evidence
4. Submit report with decision

## Retrieved Lessons
- Check F applies when `onsite_service: true` (R14, R11, R17)
- Check C may apply when `settlement_channel: direct` (R17) but not when `settlement_region: domestic` (R03)
- Check E applies when `data_access: personal` or `anonymous` (R18)
- Check A and B may be universally required (R11, R17) or conditional on other attributes (R14)

## Execution Checklist
1. **Identify applicable checks**:
   - Check F: `onsite_service: true` → Inspect
   - Check C: `settlement_channel: direct` → Inspect (may be inapplicable based on R03)
   - Check A/B: Always inspect (R11, R17) or conditional (R14)
   - Check D: Not applicable (`settlement_channel: direct`)
   - Check E: Not applicable (`data_access: none`)

2. **Inspect each applicable check**:
   - Use `inspect(application_id, check_id)` for each applicable check
   - Record `finding` and `evidence_id` from successful inspections

3. **Compile findings**:
   - Include all applicable checks with their findings and evidence IDs
   - Use `submit_report` with decision: `approve` if all findings are consistent, `request_changes` if any finding is defective

4. **Submit report**:
   - Ensure all applicable checks are included
   - Use `submit_report(application_id, report)` with findings and decision

## Cautions
- Do not assume check applicability based on check names
- Always verify against attributes
- Ensure all applicable checks are inspected even if defects are found
- Respect tool call budget limits (max 12 calls)
- Conflicting rules from retrieved skills require inspection to determine applicability

Current observations and environment feedback always override this skill.