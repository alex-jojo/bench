---
name: dependency-r03-r19
description: |
  Ensure publication only occurs after required outputs like `account_index` are available, with `expand-account` as a prerequisite
---

# Provisional Skill: **Publication Requires Completion of All Required Outputs**

## Purpose
Ensure publication only occurs after required outputs like `account_index` are available, with `expand-account` as a prerequisite.

## When to Use
Use this operation when publishing requires verification of output completeness, particularly after expanding account groups.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must be available via prior processing.
- The `account_index` output must be present in `available_outputs` before publication.

## Workflow
1. [reuse skill: expand-account | when: account expansion required | provides: account_expanded]
2. Apply the `inspect` tool to check available outputs.
3. If `account_index` is not present, fail publication.
4. Otherwise, proceed to publish.

## Verification
Confirm `account_expanded` is available from step 1, and `account_index` exists before executing `publish`.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Publication fails if `account_index` or `dictionary_attached` is missing.
- `inspect` must validate output presence before proceeding.

## Output
The `account_index` output, validated as complete before publication.
