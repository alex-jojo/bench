---
name: multi-select-ol06-r02
description: |
  Manages conditional onboarding sections with core employee details reuse
---

# Multi-Select Onboarding Section Manager (R02)

## Purpose
Handles conditional section inclusion in onboarding letters while reusing core employee details

## When to Use
When preparing an onboarding letter that requires conditional sections beyond core employee details

## Inputs / Expected Context
- Employee attributes: cross_city_move, normally_remote, support_requested
- Core employee details (position, start date, contact info) from core-employee-details

## Workflow
[reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]
1. Include **section e** (Relocation Contact & Deadline) if `cross_city_move` is true  
2. Include **section f** (Access Slot) if `normally_remote` is false  
3. Exclude **section x** (Referral Code) when `support_requested: false` and `normally_remote: false`  

## Verification
Confirm:  
- Core sections (a, b) are included via reuse with correct fields  
- Conditional sections (e, f) are included based on flag values  
- Section x is omitted when flags indicate no requirement  
- No duplicate sections exist in the final draft  

## Constraints / Guardrails
- Reused skill must be included exactly once  
- Conditional sections must respect flag values  
- No duplicate sections allowed in final draft  
- Cannot include section x when `support_requested: false` and `normally_remote: false`  

## Output
A complete onboarding letter containing:  
- Core employee details (sections a, b) from reused skill  
- Conditional sections (e, f) based on employee attributes  
- Excludes unnecessary sections (e.g., x) when flags indicate no requirement
