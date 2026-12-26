---
name: prerequisite-dependency-chain
description: |
  High-level pattern for sequential processing workflows requiring strict prerequisite validation
---

### Prerequisite Dependency Chain

## Purpose
Enforces sequential processing where each step's output is a prerequisite for subsequent operations, ensuring all dependencies are met before submission.

## When to Use
For workflows requiring ordered execution of operations with explicit input-output dependencies, such as product assembly or delivery acceptance.

## Inputs / Expected Context
- A defined sequence of operations with explicit prerequisite relationships
- Availability of starting stock or pre-processed outputs
- Acceptance rules specifying required outputs for submission

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: validate prerequisites | provides: sequential dependency enforcement]
2. Inspect intermediate results to confirm prerequisite completion
3. Submit via appropriate tool (finish_work_order or deliver) when all acceptance rule outputs are completed

## Verification
- Confirm prerequisite outputs are present in available_outputs
- Ensure submission tool aligns with acceptance rules

## Constraints / Guardrails
- Strict order enforcement: rearranging steps causes prerequisite failures
- No parallel execution of dependent operations
- Premature submission without complete outputs results in rejection
- Must explicitly declare all required outputs in acceptance rules

## Output
A validated sequence of processed outputs meeting the target's acceptance criteria, ready for submission
