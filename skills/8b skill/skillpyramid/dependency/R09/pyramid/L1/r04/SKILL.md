---
name: dependency-r09-r04
description: |
  Skill: Dictionary Attachment with Group Expansion Prerequisite
---

# Dictionary Attachment and Publication

## Purpose
Attach the account dictionary and publish the worksheet if the deliverable requires only dictionary attachment, with an explicit prerequisite to expand a group.

## When to Use
When the deliverable requires attaching the dictionary (`dictionary_attached`) and no further processing is needed, but group expansion is a prerequisite for the workflow.

## Inputs / Expected Context
The worksheet must contain the base supplier batch, and the outermost group (store, period, or account) must be available for expansion. The dictionary file must be supplied for attachment.

## Workflow
1. [reuse skill: expand-group | when: group expansion required | provides: expanded group output]
2. Apply the `load_dictionary` tool to attach the account dictionary, producing `dictionary_attached`.
3. Verify `dictionary_attached` is in `available_outputs`.
4. If the deliverable is solely `dictionary_attached`, publish the worksheet.

## Verification
Check that `dictionary_attached` is present in `available_outputs` after step 2 and that publication occurs if no further processing is required.

## Constraints / Guardrails
- Group expansion (via `expand-group`) must occur before dictionary attachment.
- The expanded group must be the outermost remaining group.
- This skill cannot be used if downstream processing (e.g., mapping, aggregation) is required beyond `dictionary_attached`.

## Output
The `dictionary_attached` output, with group expansion as a prerequisite.
