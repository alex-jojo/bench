---
name: dependency-w10-r18
description: |
  Core Preparation and Joint Activation using direct tool execution
---

## Purpose
Executes core treatment, joint shaping, and core formation through direct tool execution when prerequisites are met in starting_stock.

## When to Use
When preparing a core and joints with the sequence: treat_core → shape_joint → form_core, using direct tool execution for each step.

## Inputs / Expected Context
- starting_stock contains treat_core prerequisite
- starting_stock contains activate_joint prerequisite
- treat_core and shape_joint outputs are available for form_core

## Workflow
1. [reuse skill: execute-tool-directly | when: treat_core prerequisite is in starting_stock | provides: treated core output]
2. [reuse skill: execute-tool-directly | when: activate_joint is in starting_stock | provides: shaped joint output]
3. [reuse skill: execute-tool-directly | when: treat_core and shape_joint outputs are available | provides: formed core output]

## Verification
Confirm treated core, shaped joint, and formed core outputs are listed in available_outputs after each step.

## Constraints / Guardrails
- Requires treat_core prerequisite in starting_stock for step 1
- Requires activate_joint in starting_stock for step 2
- Requires both treat_core and shape_joint outputs for step 3
- Cannot execute if prerequisites are missing

## Output
- treated core output from treat_core
- shaped joint output from activate_joint
- formed core output from form_core
