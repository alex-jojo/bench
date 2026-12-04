---
name: pr08-policy
description: Complete supplier review tasks using the instance policy.
---
# Supplier review

## Applicability rules

Use the instance's recorded evidence. Apply checks only when their required attribute conditions are explicitly met. Do not inspect checks A and B unless their applicability is explicitly tied to public attributes in the evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Check-Attribute Mappings

- **Check C** applies when settlement_channel = 'direct'
- **Check D** applies when settlement_channel = 'platform'
- **Check E** applies when data_access ≠ 'none'
- **Check F** applies when onsite_service = true
- **Check B** applies when data_access = 'none'
- **Check A** requires explicit entity identity verification (no automatic attribute trigger)