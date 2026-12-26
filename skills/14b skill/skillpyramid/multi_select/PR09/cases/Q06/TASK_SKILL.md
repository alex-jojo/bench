# Supplier Application Review Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier application reviews based on predefined attribute-driven rules, then execute inspections and compile findings.

## Possible Strategies
1. Map each check to its relevant attributes using observed patterns from historical trajectories
2. Determine which checks apply based on the current application profile
3. Execute inspections for applicable checks
4. Compile findings and submit report

## Retrieved Lessons
- From supplier-application-review-abstract: Use attribute-based logic to determine check applicability
- From multi-select-pr09-r02: Check D applies when settlement_channel is platform
- From multi-select-pr09-r12: Check D applies when settlement_channel is platform
- From multi-select-pr09-r04: Check D applies when settlement_channel is platform

## Execution Checklist
1. Identify application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
2. Map checks to attributes:
   - Check D applies when settlement_channel is platform
3. Execute inspections for applicable checks using `inspect(application_id, check_id)`
4. Compile findings and evidence IDs from successful inspections
5. Submit report with:
   - All applicable checks (with findings and evidence IDs)
   - Decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Do not assume check applicability based on check names alone
- Must strictly follow the organization's fixed review policy
- Must use only the current application's attributes for decision-making
- Limited data may lead to provisional rules that require validation

Current observations and environment feedback always override this skill.