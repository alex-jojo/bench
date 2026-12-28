---
name: CO-co01-h04
description: |
  A skill to determine team ownership for file paths containing 'generated' directories using the file-path-team-determination shared capability.
---

# CO-co01-h04: Generated File Team Determination

## Purpose
Determine team ownership for files in SDK-generated directories using standardized path analysis.

## When to Use
When analyzing file paths that contain 'generated' directories in their hierarchy.

## Inputs / Expected Context
- A file path string to analyze
- The file path must include a 'generated' directory component

## Workflow
1. Check if the path contains a 'generated' directory (condition c). If true, delegate to [reuse skill: file-path-team-determination | when: generated directory present | provides: team assignment based on path analysis].
2. The shared skill will apply the full path interpretation rules and return the correct team assignment.

## Verification
- Test with paths like `sdk/src/orders/v2/generated/models/dispatch.ts` to confirm team assignment to @example/sdk-tooling.
- Ensure the reuse reference is correctly triggered by the presence of 'generated' in the path.

## Constraints / Guardrails
- The reuse reference is only activated when 'generated' directories are present
- The shared skill's conditions take precedence over local logic
- No external tools or dependencies are used

## Output
The determined team ownership based on the file path analysis, with 'generated' directories explicitly routed to @example/sdk-tooling
