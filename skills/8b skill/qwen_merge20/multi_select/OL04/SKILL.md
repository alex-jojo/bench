

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. Begin with an empty draft.
2. For each required section, use `write_section(section, fields)` with the exact field values from the reference data.
3. Ensure each section is written exactly once.
4. Call `submit()` only after all required sections are correctly included.

## Conditional Rules
- **Always Required:**
  - **Section a (Position & Start Date):** Always included.
  - **Section b (Contact Name & Email):** Always included.

- **Conditional Inclusion:**
  - **Section c (Training Session & Date):** Required if `cohort_training` is true.
  - **Section d (Handover Method & Date):** Required if `company_equipment` is true.
  - **Section e (Relocation Contact & Deadline):** Required if `support_requested` is true.
  - **Section f (Access Slot):** Required if `normally_remote` is true.

## Unresolved Cases
- **Section d (Handover Method & Date):** 
  - Conflicting evidence suggests it may also depend on `cross_city_move` being true. However, no consistent rule confirms this across episodes.
- **Section e (Relocation Contact & Deadline):**
  - While `support_requested` is the primary trigger, `cross_city_move` may interact with it in untested scenarios.
- **Section f (Access Slot):**
  - `cross_city_move` may influence inclusion, but this is unconfirmed. The evidence from R01 (omission of section f despite `normally_remote` = true) indicates it is required when `normally_remote` = true.

## Key Constraints
- **No Duplicates:** Writing a section more than once invalidates the draft (reward = 0).
- **Field Accuracy:** Section inclusion alone is insufficient; field values must match reference data exactly (e.g., R04's incorrect date caused task failure).
- **Policy Limitations:** Sections are required based on at most two attributes. Unresolved interactions between attributes (e.g., `cross_city_move` + `support_requested`) remain untested.

## Notes
- A single episode cannot confirm universal rules. For example, `cross_city_move` may override or interact with other flags (e.g., `support_requested`).
- The skill prioritizes rules with clear evidence (e.g., `normally_remote` = true requires section f) while noting unresolved dependencies.
```