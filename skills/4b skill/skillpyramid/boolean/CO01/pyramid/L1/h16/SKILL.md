---
name: CO-co01-h16
description: |
  Determines team ownership for files not matching specific conditions by delegating to the file path analysis skill.
---

# CO-co01-h16

## Purpose
Delegates file path analysis to a standardized skill for team ownership determination.

## When to Use
When analyzing file paths that do not meet specific team assignment conditions.

## Inputs / Expected Context
- A file path string to analyze for team ownership.

## Workflow
[reuse skill: file-path-team-determination | when: analyzing file paths | provides: team ownership determination]
The skill delegates path analysis to the standardized file-path-team-determination skill, which systematically applies the path interpretation rules to determine the correct team based on directory structure and file extensions.

## Verification
- Confirm that the delegation correctly applies the path analysis rules from the file-path-team-determination skill.
- Validate that the default team assignment (`@example/core`) is correctly triggered when no conditions are met.

## Constraints / Guardrails
- Delegation follows the exact workflow of the file-path-team-determination skill.
- No modifications are made to the original path analysis logic.
- The default team assignment remains unchanged when no conditions are satisfied.

## Output
The determined team ownership based on the file path analysis, delegated from the file-path-team-determination skill.
