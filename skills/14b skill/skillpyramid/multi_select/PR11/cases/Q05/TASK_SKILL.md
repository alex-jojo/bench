# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine check applicability for supplier applications based on public attributes and submit findings

## Possible Strategies
1. Map each check to its relevant attributes using the organization's fixed policy
2. Inspect checks in any order, using the current application ID
3. Submit report with findings and evidence IDs from this episode

## Retrieved Lessons
- supplier-review-policy-based-on-public-attributes: Each check is a Boolean function of up to two public attributes
- multi-select-pr11-r16: Direct settlement documents (C) applies when settlement_channel is direct. Onsite staff credentials (F) applies when onsite_service is true

## Execution Checklist
1. Identify applicable checks based on:
   - Check C (Direct settlement documents) when settlement_channel is direct
   - Check F (Onsite staff credentials) when onsite_service is true
2. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record finding and evidence_id from the response
3. Submit report with:
   a. All applicable checks (C and F in this case)
   b. Decision: approve if all findings are consistent, else request_changes

## Cautions
- Never assume check applicability based on check names
- Always use the current application ID (P1 in this case)
- Do not inspect checks not mapped to the current attributes
- Reserve one call for final submission

Current observations and environment feedback always override this skill.