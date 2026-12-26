# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service requirements.

## Possible Strategies
1. Map each check (A-F) to its required attributes based on historical patterns
2. Execute inspect calls for applicable checks based on observed attributes
3. Aggregate findings and evidence IDs
4. Submit final report with decision

## Retrieved Lessons
- Check C (Direct settlement documents) applies only when settlement_channel == "direct" (multi-select-pr06-r18)
- Check D (Platform payment authorization) applies only when settlement_channel == "platform" (multi-select-pr06-r18)
- Check E (Data processing terms) applies when data_access != "none" (multi-select-pr06-r04)
- Check F (Onsite staff credentials) applies when onsite_service == true (multi-select-pr06-r05)
- Check A and B may be universally required but require material verification (multi-select-pr06-r06)

## Execution Checklist
1. **Inspect Check D** since settlement_channel == "platform"
2. **Do not inspect Check C** since settlement_channel != "direct"
3. **Do not inspect Check E** since data_access == "none"
4. **Do not inspect Check F** since onsite_service == false
5. **Do not inspect Check A/B** without material verification (no attributes confirmed)
6. **Submit report** with only applicable checks (D) and decision based on findings

## Cautions
- Do not assume check applicability from check names alone
- Verify attribute dependencies for each check
- Ensure all 12 tool calls are budgeted for inspections and submission
- Avoid inspecting checks with unconfirmed attribute dependencies

Current observations and environment feedback always override this skill.