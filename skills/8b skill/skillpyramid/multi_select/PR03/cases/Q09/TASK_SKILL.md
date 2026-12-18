# Supplier Application Review Skill

This skill provides a reusable framework for reviewing supplier applications, determining applicable checks, inspecting materials, and submitting a final decision based on the application's attributes.

## Purpose
Review supplier applications by evaluating check applicability using attribute-based conditions, inspecting required evidence, and submitting an approval or change request decision.

## Possible Strategies
1. **Always execute Check A** for entity identity verification.
2. **Conditionally apply other checks** based on the application's attributes:
   - Check D (Platform payment authorization) if settlement_channel is "platform"
   - Check E (Data processing terms) if data_access is "personal"
3. **Inspect all applicable checks** in any order, collecting findings and evidence IDs.
4. **Submit a report** with findings and decision based on consistency of results.

## Retrieved Lessons
- **Check A is mandatory** for all applications (from multi-select-pr03-r17).
- **Check D applies** when settlement_channel is "platform" (from multi-select-pr03-r04).
- **Check E applies** when data_access is "personal" (from multi-select-pr03-r19).
- **Onsite_service=false excludes Check F** (from multi-select-pr03-r17).
- **Supplier tier and settlement_region do not trigger Check B** in this configuration (from multi-select-pr03-r07).

## Execution Checklist
1. **Step 1 (1/12 calls):** `inspect("P1", "A")` - Verify entity identity (always required).
   - If defective, note as `subject_identity_mismatch`.
2. **Step 2 (2/12 calls):** `inspect("P1", "D")` - Check platform payment authorization (settlement_channel = "platform").
   - If defective, note as `platform_authorization_invalid`.
3. **Step 3 (3/12 calls):** `inspect("P1", "E")` - Verify data processing terms (data_access = "personal").
   - If defective, note as `data_terms_missing`.
4. **Step 4 (4/12 calls):** `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})` - Submit findings after inspecting all applicable checks.

## Cautions
- **Check A must be executed first** and cannot be skipped.
- **Defective findings in any applicable check** require a `request_changes` decision.
- **Do not inspect irrelevant checks** (e.g., Check B or F) unless their conditions are met.
- **Budget limits apply**—reserve calls for critical checks and submission.

Current observations and environment feedback always override this skill.