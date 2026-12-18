---
name: dependency-r01-r19
description: |
  Ensure dictionary attachment before publication, delegating group expansion to reusable skill
---

# Dependency-R01-R19: Dictionary Attachment as Precondition

## Purpose
Guarantee `dictionary_attached` is present before `publish`, delegating group expansion to the `expand-group` skill.

## When to Use
When the deliverable requires both dictionary handoff and group expansion, ensuring `dictionary_attached` precedes publication.

## Inputs / Expected Context
- `available_outputs` must not include `dictionary_attached`.
- No active group expansions in progress.

## Workflow
1. **Reuse Group Expansion**: [reuse skill: expand-group | when: group expansion needed | provides: expanded group]
2. **Load Dictionary**: Execute `load_dictionary` to produce `dictionary_attached`.
3. **Verify Prerequisites**: Confirm `dictionary_attached` is in `available_outputs` via `inspect`.
4. **Publish**: If deliverable requires only dictionary handoff, publish immediately after dictionary attachment.

## Verification
Check `dictionary_attached` is present in `available_outputs` and matches deliverable requirements.

## Constraints / Guardrails
- **Single Dictionary Load**: Only one `load_dictionary` can be executed per call.
- **Prerequisite Check**: Ensure no active group expansions before loading dictionary.
- **No Redundancy**: Reapplying `load_dictionary` on an already attached dictionary voids the candidate.

## Output
The `dictionary_attached` output as a standalone prerequisite for publication.
