---
name: relocation-support-requirements
description: |
  Determines when relocation support (section e) is required based on employee attributes
---

# Relocation Support Requirements

## Purpose
Identifies when section **e** (Relocation support) must be included in onboarding workflows.

## When to Use
- When `support_requested = true` (employee has requested relocation support)

## Inputs / Expected Context
- `support_requested` (boolean): Indicates if the employee has requested relocation support
- `cross_city_move` (boolean): Indicates if the employee is moving between cities
- `company_equipment` (boolean): Indicates if the company provides equipment
- `normally_remote` (boolean): Indicates if the employee typically works remotely
- `cohort_training` (boolean): Indicates if the employee will attend cohort training

## Workflow
1. Check if `support_requested = true`
2. If true, require section **e** (Relocation support)
3. This rule operates independently of other factors like `cross_city_move` or `company_equipment`

## Verification
- Confirm section **e** is included when `support_requested = true`
- Ensure section **e** is excluded when `support_requested = false`

## Constraints / Guardrails
- This skill only applies to relocation support requirements
- Does not override other policies for equipment handover (d), remote access (f), or training schedule (c)
- No dependency on `cross_city_move` or `company_equipment` for triggering this requirement

## Output
- Section **e** (Relocation support) when `support_requested = true`
