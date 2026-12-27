---
name: CO-co08-h07
description: |
  Determines team ownership for file paths by delegating to directory-structure-analysis for structured evaluation
---

# CO-co08-h07

## Purpose
Delegates directory structure analysis to a specialized skill for consistent team assignment

## When to Use
When evaluating file paths for team assignment based on directory structure and filename patterns

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: evaluating file path | provides: team assignment]
