---
name: dependency-w11-r04
description: |
  Shaped Joint Production with Prerequisite Validation
---

# Shaped Joint Production with Prerequisite Validation

## Purpose  
Produce a shaped joint output by applying the `shape_joint` tool to a pre-existing activated joint, with explicit validation of required prerequisites.

## When to Use  
When the starting stock includes `output:activate_joint` and the target is to produce `output:shape_joint` via the `shape_joint` tool, ensuring no redundant operations are executed.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Starting stock must include `output:activate_joint`  
- `shape_joint` tool is available  
- [reuse skill: validate-processing-prerequisites | when: checking prerequisites for shape_joint | provides: confirmed prerequisites met]

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: checking prerequisites for shape_joint | provides: confirmed prerequisites met]  
2. Use `inspect` to confirm `output:activate_joint` is present in starting stock.  
3. Apply `shape_joint` tool to `output:activate_joint` to produce `output:shape_joint`.  
4. Use `finish_work_order` to submit the shaped joint as the target.  

## Verification  
- `inspect` confirms `output:activate_joint` is available before step 3.  
- `output:shape_joint` is explicitly produced by `shape_joint` tool.  
- No redundant operations (e.g., calibration or assembly) are executed.  

## Constraints / Guardrails  
- Prerequisite validation must succeed before executing `shape_joint`.  
- Reusing `output:activate_joint` from starting stock avoids redundant processing.  
- Do not re-execute `shape_joint` if `output:shape_joint` already exists (would scrap workpiece).  

## Output  
`output:shape_joint` produced via `shape_joint` tool after confirming `output:activate_joint` is available.
