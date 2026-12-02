---
name: dependency-r02-r14
description: |
  Avoid redundant `load_dictionary` calls when `dictionary_attached` is already in `starting_stock`.
---

# Avoid Redundant Dictionary Load

## Purpose
Prevent unnecessary `load_dictionary` operations by checking if `dictionary_attached` is already available in the initial worksheet.

## When to Use
- The worksheet contains `dictionary_attached` in `starting_stock`.
- The task requires avoiding redundant operations to maintain efficiency.

## Inputs / Expected Context
- A worksheet with `dictionary_attached` explicitly listed in `starting_stock`.
- No prior `load_dictionary` operations executed.

## Workflow
1. **Check Availability**: Verify if `dictionary_attached` is present in `starting_stock`.
2. **Skip Load**: If confirmed, skip calling `load_dictionary` to avoid redundancy.
3. **Proceed**: Allow subsequent operations (e.g., expansion) to proceed without reattaching the dictionary.

## Verification
- Confirm `load_dictionary` is not called when `dictionary_attached` is already in `starting_stock`.
- Ensure no candidate voids occur due to redundant operations.

## Constraints / Guardrails
- **No Dictionary Check**: This skill does not handle cases where `dictionary_attached` is absent.
- **Single Use**: This check is valid only for the initial worksheet state; subsequent changes are outside its scope.

## Output
A worksheet with `dictionary_attached` preserved from `starting_stock`, enabling downstream operations like expansion without redundant steps.

[reuse skill: expand-group-to-expanded-output | when: dictionary_attached is confirmed | provides: direct group expansion]
