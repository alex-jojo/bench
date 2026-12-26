

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Initialize an empty draft.
2. Evaluate the five facts in the work order.
3. Add sections based on the conditional rules below.
4. Submit when all required sections are added exactly once.

## Conditional Rules
- **Add "a" (Appointment)**: Always required.  
  - *Evidence:* Consistently rewarded in all trajectories.  
  - *Exception:* No known exceptions; this is a universal requirement.

- **Add "b" (Onboarding contact)**: Required if `support_requested = true`.  
  - *Evidence:* Trajectory includes "b" when relocation support is requested.  
  - *Exception:* No known exceptions; this is a direct dependency.

- **Add "c" (Training schedule)**: Required if `cohort_training = true`.  
  - *Evidence:* Trajectory includes "c" when cohort training is true.  
  - *Exception:* No known exceptions; this is a direct dependency.

- **Add "d" (Equipment handover)**: Required if `company_equipment = true`.  
  - *Evidence:* Trajectory includes "d" when equipment is issued.  
  - *Exception:* No known exceptions; this is a direct dependency.

- **Add "e" (Relocation support)**: Required if `support_requested = true`.  
  - *Evidence:* Trajectory includes "e" when relocation support is requested.  
  - *Exception:* No known exceptions; this is a direct dependency.

- **Add "f" (Remote access)**: Required if `normally_remote = true`.  
  - *Evidence:* Trajectory includes "f" when remote work is true.  
  - *Exception:* No known exceptions; this is a direct dependency.

## Unresolved Cases
- **Section "x" (Referral award)**:  
  - *Status:* Unresolved. Added in some trajectories but not tied to any fact.  
  - *Possibility:* May depend on unobserved conditions (e.g., referral status).

- **Section "y" (Anniversary benefit)**:  
  - *Status:* Unresolved. Added in some trajectories but not tied to any fact.  
  - *Possibility:* May depend on unobserved conditions (e.g., hire date alignment).

- **Section "c" (Training schedule)**:  
  - *Status:* Confirmed by evidence, but some trajectories omitted it despite `cohort_training = true`.  
  - *Possibility:* Policy may require additional conditions (e.g., on-site work).

- **Section "f" (Remote access)**:  
  - *Status:* Confirmed by evidence, but some trajectories omitted it despite `normally_remote = true`.  
  - *Possibility:* Policy may require additional conditions (e.g., equipment issuance).

## Notes
- **Precedence:** Always apply direct dependencies (e.g., `support_requested = true` triggers "b" and "e") before considering exceptions.
- **Output Requirements:** Submit only when all required sections are added exactly once. Duplicates or missing sections fail the task.
- **Conflict Resolution:** Conflicts between rules (e.g., "c" vs. "x") are resolved by prioritizing direct dependencies over untested possibilities.
```