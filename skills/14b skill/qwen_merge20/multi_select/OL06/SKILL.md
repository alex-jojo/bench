

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Start with Section "a" (Appointment)** — always required for all onboarding tasks.
2. **Add Section "d" (Equipment handover)** if `company_equipment` is true.
3. **Add Section "c" (Training schedule)** if `cohort_training` is true.
4. **Add Section "e" (Relocation support)** if both `cross_city_move` and `support_requested` are true.
5. **Add Section "f" (Remote access)** if `normally_remote` is true.
6. **Avoid Sections "x" (Referral award)** and **"y" (Anniversary benefit)** — they are unrelated to the provided facts and often lead to task failure.
7. **Submit** the draft when all required sections are included exactly once.

---

## Conditional Rules

### Always Required
- **a (Appointment)**: Mandatory for all onboarding tasks (supported in all trajectories).
- **d (Equipment handover)**: Required when `company_equipment` is true (R01, R03, R18).

### Conditional Requirements
- **c (Training schedule)**: Required if `cohort_training` is true (R01, R02, R16).  
  - *Conflict*: Some trajectories (R05, R07) show `c` added when `cohort_training` is false. No clear rule resolves this; avoid unless `cohort_training` is explicitly true.
- **e (Relocation support)**: Required if `cross_city_move` is true **and** `support_requested` is true (R01, R15).  
  - *Conflict*: Some trajectories (R02, R12) show `e` added when `cross_city_move` is true but `support_requested` is false. Uncertain if this is policy or error.
- **f (Remote access)**: Required if `normally_remote` is true (R03, R04).  
  - *Conflict*: Some trajectories (R02, R12) show `f` added when `normally_remote` is false. Uncertain if this is policy or error.

---

## Excluded/Untested Sections
- **x (Referral award)** and **y (Anniversary benefit)**: No factual or policy linkage in any trajectory. Their inclusion leads to task failure (R01, R14). **Avoid** unless policy explicitly mandates them.

---

## Unresolved Cases
- **Section "c" (Training schedule)**: Unclear if required when `cohort_training` is false (R05, R07).
- **Section "e" (Relocation support)**: Unclear if required when `cross_city_move` is true but `support_requested` is false (R02, R12).
- **Section "f" (Remote access)**: Unclear if required when `normally_remote` is false (R02, R12).

---

## Final Notes
- Follow the **explicit rules** for `a`, `d`, `c`, `e`, and `f` based on provided facts.
- **Avoid** `x` and `y` unless policy explicitly requires them.
- If **conflicts** arise (e.g., `c` or `e`), use the most supported rule (e.g., `c` only when `cohort_training` is true).
- Submit only when the draft contains **exactly** the required sections.
```