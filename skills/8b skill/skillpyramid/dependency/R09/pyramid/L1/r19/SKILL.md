---
name: dependency-r09-r19
description: |
  Provisional Skill: **Dictionary Attachment with Group Expansion Precondition**
---

# Provisional Skill: **Dictionary Attachment with Group Expansion Precondition**

## Purpose
Attach the account dictionary to the worksheet after ensuring required group expansion operations are completed, as mandated by specific deliverable workflows.

## When to Use
When the deliverable requires both group expansion and dictionary attachment (e.g., "Dictionary handoff" work orders). This skill ensures group expansion prerequisites are met before attaching the dictionary.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for group expansion. The group must be the outermost remaining group before dictionary attachment.

## Workflow
1. [reuse skill: expand-group | when: group expansion required | provides: expanded group output]
2. Apply the `load_dictionary` tool to attach the dictionary to the worksheet.

## Verification
Check that `dictionary_attached` appears in `available_outputs` after successfully executing the `load_dictionary` tool.

## Constraints / Guardrails
- This rule applies only to work orders requiring both group expansion and dictionary attachment.
- The group must be the outermost remaining group before expansion.
- The `expand-group` operation is single-use and voids the candidate if reapplied.

## Output
The `dictionary_attached` output as required by the deliverable, with group expansion prerequisites fulfilled.
