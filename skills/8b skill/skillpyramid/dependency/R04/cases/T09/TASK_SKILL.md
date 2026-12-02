# Source Posting Extraction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with required metadata (period, store, source account, signed amount) from the base worksheet when `source_rows` is not directly available.

## Possible Strategies
1. Expand store, account, and period groups to unlock `source_rows`
2. Validate required fields exist in worksheet
3. Publish final output

## Retrieved Lessons
- **dependency-r04-r08**: Requires expanding store, account, and period groups to enable `source_rows` publication
- **expand-store**: Provides pattern for group expansion with single-use processing
- **dependency-r04-r10**: Highlights dictionary attachment and expansion requirements for mapping

## Execution Checklist
1. Execute `expand_store` (1 call, 1 work unit) - Open store group
2. Execute `expand_account` (1 call, 1 work unit) - Open account group
3. Execute `expand_period` (1 call, 1 work unit) - Open period group
4. Inspect `available_outputs` (1 call, 0 work units) - Confirm `source_rows` is unlocked
5. Publish worksheet (1 call, 0 work units) - Submit when `source_rows` matches deliverable criteria

## Cautions
- Missing group expansions will block `source_rows` availability
- Work unit limits restrict parallel operations (max 3 work units)
- Publication requires complete output structure with all required fields
- Cannot reapply expansions after publication due to single-use processing rules

Current observations and environment feedback always override this skill.