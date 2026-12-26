# Attach Account Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the required account dictionary to the worksheet to fulfill the work order's target of having `dictionary_attached` as a produced output.

## Possible Strategies
1. **Check for Pre-Attached Dictionary**: Use `inspect` to verify if `dictionary_attached` is already present. If yes, skip subsequent steps.
2. **Expand Account Group**: Apply `expand_account` to materialize `account_expanded`, as `load_dictionary` requires this prerequisite.
3. **Attach Dictionary**: Use `load_dictionary` to attach the account dictionary, which produces `dictionary_attached`.
4. **Publish**: Submit the worksheet for delivery once `dictionary_attached` is confirmed.

## Retrieved Lessons
- **`load_dictionary` requires `account_expanded`** (dependency-r10-r09): Ensure `expand_account` is called before `load_dictionary`.
- **Minimal Calls**: Prioritize steps that directly produce the required output (`dictionary_attached`) to meet resource constraints.
- **Publication Triggers**: `publish` is valid only when `dictionary_attached` is explicitly present in `available_outputs`.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to check if `dictionary_attached` is already available. If yes, skip to publication.
2. **Expand Account Group**: Call `expand_account` to generate `account_expanded` (required for `load_dictionary`).
3. **Attach Dictionary**: Execute `load_dictionary` to produce `dictionary_attached`.
4. **Verify Output**: Confirm `dictionary_attached` is in `available_outputs` via `inspect`.
5. **Publish Worksheet**: Use `publish` to submit the worksheet for the deliverable.

## Cautions
- **Avoid Redundant Operations**: Do not reapply `load_dictionary` if the dictionary is already attached.
- **Prerequisite Order**: Always expand `account_group` before calling `load_dictionary` to prevent failures.
- **Resource Constraints**: Use minimal calls (expand_account + load_dictionary = 2 calls) to stay within `release_candidates` (1) and `work_units` (2).
- **Environment Feedback**: Current observations override this skill; adapt steps if `inspect` reveals unexpected states (e.g., `account_expanded` already present).

Current observations and environment feedback always override this skill.