

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. Begin with an empty draft.
2. For each section, evaluate its inclusion based on the following rules.
3. Use `write_section(section, fields)` with exact field values from the reference.
4. Submit only when all required sections are included with correct fields.

## Conditional Rules

### Always Required
- **Section "a" (Position & Start Date)**: Mandatory in all cases.  
  - *Fields*: `position`, `start_date`.  
  - *Evidence*: Included in all successful attempts (R01-R20).

- **Section "b" (Contact Name & Email)**: Mandatory in all cases.  
  - *Fields*: `contact_name`, `email`.  
  - *Evidence*: Always included (R01-R20).

---

### Attribute-Driven Inclusion

#### **Section "f" (Access Slot)**
- Required if:  
  - `support_requested` is **true** (R01, R05, R10).  
  - `normally_remote` is **true** (R04, R14, R16).  
  - `cross_city_move` is **true** (R07, R15).  
  - *Exception*: If `normally_remote` is **false**, section "f" is **not** required (R03).  
  - *Note*: Field values must match reference (R20).

#### **Section "d" (Handover Method & Date)**
- Required if:  
  - `cross_city_move` is **true** (R03, R07, R15).  
  - `company_equipment` is **true** (R04, R17).  
  - *Unresolved*: Could depend on other attributes (R08, R18).

#### **Section "e" (Relocation Contact & Deadline)**
- Required if:  
  - `cross_city_move` is **true** and `support_requested` is **true** (R15, R17).  
  - `support_requested` is **true** (R05, R16).  
  - *Excluded if*: `support_requested` is **false** (R03, R18).  
  - *Note*: May depend on `cross_city_move` alone (R15).

#### **Section "c" (Training Session & Date)**
- Required if:  
  - `cohort_training` is **true** (R03, R04, R05).  
  - *Unresolved*: May depend on `normally_remote` (R07, R19).  
  - *Excluded if*: `cohort_training` is **false** (R18).

#### **Section "x" (Referral Code)**
- **Not required** if:  
  - `normally_remote` is **true** (R10).  
  - `support_requested` is **true** (R05).  
  - *Unresolved*: May depend on `company_equipment` or other flags (R02, R18).

---

## Unresolved Cases

### Conflicting Triggers
- **Section "f"**: Could be triggered by `support_requested`, `normally_remote`, or `cross_city_move`. No single rule dominates (R01, R05, R10, R16).
- **Section "d"**: May depend on `cross_city_move` or `company_equipment` (R04, R07, R17, R18).

### Field Value Accuracy
- A section is **not** counted as correct if any field value mismatches the reference (R20).  
- Example: `access_slot` must match reference (e.g., "2027-12-13 14:00 UTC").

### Duplicates
- Duplicate sections (e.g., "a") are **not** rewarded (R15).  
- Only one copy of each required section is allowed.

---

## Exceptions & Precedence

1. **Section "x"**: Explicitly excluded in R10 (normally_remote = true) and R02 (support_requested = true).  
2. **Section "e"**: Excluded when `support_requested` is false (R03, R18).  
3. **Section "c"**: Excluded when `cohort_training` is false (R18).  
4. **Section "d"**: Excluded when `cross_city_move` is false (R04, R18).

---

## Resolved Cases

- **Section "a" & "b"**: Always included regardless of attributes (R01-R20).  
- **Section "f"**: Required for `support_requested` = true (R01, R05), `normally_remote` = true (R04, R14), or `cross_city_move` = true (R07, R15).  
- **Section "d"**: Required for `cross_city_move` = true (R03, R07) or `company_equipment` = true (R04, R17).  
- **Section "e"**: Required for `cross_city_move` = true and `support_requested` = true (R15, R17).  

---

## Unresolved Cases (No Evidence)

- **Section "x"**: Could be required if `company_equipment` = true (R02, R18).  
- **Section "c"**: Could be required if `normally_remote` = true (R07, R19).  
- **Section "d"**: Could be required if `support_requested` = true (R05, R16).  

---

## Final Notes
- A failed submission in one case does **not** invalidate rules for other cases (e.g., R02's section "x" exclusion does not rule out its inclusion in other scenarios).  
- All sections must be included **exactly once** with **correct field values** for task success.  
- Use the reference sheet to verify field values for all sections.  
```