# Dictionary Attachment Handoff Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet batch and publish the worksheet to fulfill the dictionary handoff deliverable.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to produce `dictionary_attached`
2. Verify `dictionary_attached` is available in `available_outputs`
3. Publish the worksheet with the attached dictionary

## Retrieved Lessons
- **Dependency-r01-r19**: Dictionary attachment must precede publication to avoid rejection
- **Dependency-r01-r13**: Account expansion requires dictionary attachment and indexing
- **Dependency-r01-r20**: Dictionary loading is prerequisite for group expansions and publication

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (costs 1 call)
2. **Inspect Outputs**: Use `inspect` to confirm `dictionary_attached` is in `available_outputs` (costs 0 calls)
3. **Publish Worksheet**: Use `publish` to submit the worksheet with attached dictionary (costs 1 call)

## Cautions
- Verify `dictionary_attached` appears in `available_outputs` before publishing
- Monitor remaining work units (2 available)
- Ensure no other required outputs (like `account_index`) are missing
- This skill assumes no group expansions are needed for this deliverable

Current observations and environment feedback always override this skill.