---
name: CO-co03-h11
description: |
  Determines team assignment for test paths using condition priority, with reuse of payments module logic for relevant paths
---

# Test Team Assignment Logic

## Purpose
Assigns the correct team to test paths based on condition priority, with delegation to payments module logic for relevant paths.

## When to Use
- Paths starting with sdk/tests/
- When test paths require team assignment based on condition priority
- For paths that do not override conditions like generated/v2/models

## Inputs / Expected Context
- File paths under sdk/tests/
- Test-related file extensions (py, ts, etc.)
- Directory structure containing test components

## Workflow
1. Identify file path starting with sdk/tests/
2. Verify directory structure for test components
3. [reuse skill: payments-module-logic | when: path in sdk/src/payments/... | provides: payments module logic]
4. Apply standardized test processing logic
5. Ensure consistent team assignment for test paths

## Verification
- Confirm team assignment is @example/sdk-tooling for paths matching condition b
- Validate that payments module logic is applied for relevant paths
- Check that condition priority (a > b > c/d/e) is maintained

## Constraints / Guardrails
- Only applies to files in sdk/tests/ directory
- Reuse of payments module logic is conditional on path in sdk/src/payments/...
- Preserves original file context while applying shared logic
- Does not conflict with quality/core/tooling teams for overriding paths

## Output
Standardized test team assignment logic with reuse of payments module logic for relevant paths
