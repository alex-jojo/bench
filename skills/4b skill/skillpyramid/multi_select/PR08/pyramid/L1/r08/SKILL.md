---
name: multi-select-pr08-r08
description: |
  Supplier Review Applicability Rules
---

# Supplier Review Applicability Rules

## Purpose
Determine which supplier review checks (A–F) apply based on five public attributes using a standardized rule engine.

## When to Use
- When evaluating supplier applications for review checks
- When determining which checks to inspect based on attribute values
- When needing a standardized way to apply check applicability rules

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
[reuse skill: check-applicability-rules | when: evaluating supplier attributes | provides: applicable checks A–F]
