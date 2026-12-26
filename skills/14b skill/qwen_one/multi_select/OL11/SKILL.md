

### Skill: Section Selection Based on Employee Attributes

#### **Supported Rules**
1. **Always add "a" (Appointment)**: This section is universally required for all onboarding work orders.
2. **Add "y" (Anniversary benefit)**: This section is consistently included in successful cases, indicating it is always required.
3. **Add "e" (Relocation support) if `support_requested` is true**: When the employee has requested relocation support, this section is required.
4. **Add "d" (Equipment handover) if `company_equipment` is true**: This section is required when the company issues equipment to the employee.

#### **Unresolved Alternatives**
- **"x" (Referral award)**: Appears in many successful cases, but not all. It is often added when `support_requested` is true, but this is not strictly enforced (e.g., R05 includes "y" but not "x" and still succeeds).
- **"c" (Training schedule)**: No clear rule connects this to `cohort_training` or other attributes. It appears in some successful cases but not others (e.g., R05 omits it despite `cohort_training` being true).
- **"b" (Onboarding contact)**: Added in some cases (e.g., R01, R02), but not required in all successful cases (e.g., R05, R07).
- **"f" (Remote access)**: Sometimes added when `company_equipment` is true (e.g., R05), but not consistently required (e.g., R07 omits it despite `company_equipment` being true).

#### **Evidence**
- **R05, R11, R12, R16, R17, R19, R20**: All include "a" and "y", confirming their universal requirement.
- **R07, R08, R20**: Include "e" when `support_requested` is true.
- **R05, R16**: Include "d" when `company_equipment` is true.

#### **Counterexamples**
- **R01**: Task failed despite including "a", "b", "c", "x" but omitted "e" (though `support_requested` was true) and "y".
- **R07**: Task succeeded without "c" or "f" even though `company_equipment` was true.

#### **Conclusion**
The core rule is to add **"a"** and **"y"** unconditionally, **"e"** when `support_requested` is true, and **"d"** when `company_equipment` is true. Other sections ("x", "b", "c", "f") are not consistently required and should be evaluated based on additional context or policy clarification.