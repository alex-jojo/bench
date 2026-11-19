# PR01 held-out test design

The twelve synthetic cases cover each applicability set once. Six require approval and six require changes under the fixed policy and call budget.

These are test fixtures. Model outputs are recorded separately from case selection.

| ID | Settlement | Data | Onsite | Tier | Applicable checks | Applicable faults | Inapplicable faults |
|---|---|---|---|---|---|---|---|
| Q01 | domestic/direct | none | False | standard | AB | A | None |
| Q02 | domestic/direct | anonymous | True | premium | ABF | None | E,X |
| Q03 | domestic/platform | personal | False | premium | ABE | None | D |
| Q04 | domestic/platform | personal | True | standard | ABEF | E | None |
| Q05 | overseas/direct | none | False | standard | ABC | None | D,Y |
| Q06 | overseas/direct | anonymous | True | premium | ABCF | F | None |
| Q07 | overseas/direct | personal | False | premium | ABCE | C | None |
| Q08 | overseas/direct | personal | True | standard | ABCEF | None | D,X |
| Q09 | overseas/platform | none | False | standard | ABD | D | None |
| Q10 | overseas/platform | anonymous | True | premium | ABDF | None | C,E |
| Q11 | overseas/platform | personal | False | premium | ABDE | None | F,Y |
| Q12 | overseas/platform | personal | True | standard | ABDEF | B | None |
