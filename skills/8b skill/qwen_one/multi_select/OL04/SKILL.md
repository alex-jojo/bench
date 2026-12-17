

**Skill: Onboarding Section Selection Rules**

**Supported Rules:**
1. **Section a (Appointment)** is always required.
2. **Section b (Onboarding contact)** is required if `cross_city_move` is true **and** `support_requested` is true.
3. **Section c (Training schedule)** is required if `support_requested` is true.
4. **Section d (Equipment handover)** is required if `company_equipment` is true.
5. **Section e (Relocation support)** is required if `support_requested` is true.
6. **Section f (Remote access)** is required if `normally_remote` is false.
7. **Section x (Referral award)** is required if `normally_remote` is true **or** `support_requested` is true.
8. **Section y (Anniversary benefit)** is required if `normally_remote` is true **or** `support_requested` is true.

**Unresolved Cases:**
- **Section x/y** may be added even when `support_requested` is false (e.g., R06, R20), suggesting possible exceptions or additional criteria not captured in the examples.
- **Section c** is added in cases where `support_requested` is true, but also in cases where it is false (e.g., R03), indicating potential overlap with other rules.

**Citations:**
- **R03** (success): `support_requested` true → added c, f, x.
- **R06** (success): `support_requested` false → added d, e, x, y.
- **R07** (success): `support_requested` true → added x, y.
- **R10** (success): `cross_city_move` true, `support_requested` true → added b, y.

**Notes:** The rules prioritize `support_requested` and `normally_remote` as primary triggers. However, some cases (e.g., R06) show inconsistencies, requiring further validation.