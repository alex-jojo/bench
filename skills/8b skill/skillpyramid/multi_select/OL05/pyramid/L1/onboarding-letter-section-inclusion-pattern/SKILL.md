---
name: onboarding-letter-section-inclusion-pattern
description: |
  Abstract pattern for conditionally including onboarding letter sections based on employee attributes and work order data.
---

# Onboarding Letter Section Inclusion Pattern

## Purpose
Defines a generalized framework for determining which sections must be included in an onboarding letter based on employee attributes and work order context.

## When to Use
- When generating an onboarding letter for a new employee
- When evaluating conditional section requirements based on attribute values

## Inputs / Expected Context
- `cross_city_move` (boolean): Indicates if the employee is relocating
- `normally_remote` (boolean): Indicates if the employee works remotely
- `support_requested` (boolean): Indicates if relocation support is requested
- `company_equipment` (boolean): Indicates if the company provides equipment
- `cohort_training` (boolean): Indicates if cohort training is required
- `contact_name` (string): Contact information for the employee

## Workflow
1. **Mandatory Sections**  
   - Section "a" (Position & Start Date): Always required  
   - Section "b" (Contact Info): Always required  

2. **Conditional Sections**  
   - Section "c" (Training): Required if `cohort_training` is true  
   - Section "d" (Handover): Required if `company_equipment` is true  
   - Section "e" (Relocation): Required if both `cross_city_move` and `support_requested` are true  
   - Section "f" (Access Slot): Required if `normally_remote` is true  

3. **Attribute-Driven Logic**  
   - Sections are determined by up to two attributes per section  
   - All fields must exactly match reference data for validation  

## Verification
- Confirm all required sections are included with correct fields  
- Ensure no unneeded sections (e.g., "x", "y") are added  
- Validate conditional rules match attribute values  

## Constraints / Guardrails
- Sections must be unique in the draft; duplicates are rejected  
- Rules apply to up to two attributes per section  
- Field values must match reference data exactly  
- Unresolved conditions require further testing  

## Output
- A letter containing exactly the required sections with correct fields  
- No unneeded sections or duplicate entries  
- All conditional rules aligned with attribute values  

[reuse skill: multi-select-ol05-r02 | when: cross_city_move, company_equipment, normally_remote, support_requested | provides: conditional section inclusion for d, f, and other attributes]  
[reuse skill: multi-select-ol05-r04 | when: cohort_training, company_equipment, normally_remote | provides: training and handover rules]  
[reuse skill: multi-select-ol05-r05 | when: support_requested, normally_remote | provides: relocation and remote access rules]  
[reuse skill: multi-select-ol05-r06 | when: cross_city_move, support_requested | provides: relocation support logic]  
[reuse skill: multi-select-ol05-r09 | when: cross_city_move | provides: cross-city move specific rules]  
[reuse skill: multi-select-ol05-r10 | when: normally_remote | provides: remote work rules]  
[reuse skill: multi-select-ol05-r12 | when: company_equipment, support_requested | provides: handover accuracy checks]  
[reuse skill: multi-select-ol05-r13 | when: company_equipment, support_requested | provides: benefit name rules]  
[reuse skill: multi-select-ol05-r19 | when: cross_city_move, normally_remote | provides: duplicate section handling]  
[reuse skill: multi-select-ol05-r20 | when: cross_city_move, normally_remote | provides: field value validation]
