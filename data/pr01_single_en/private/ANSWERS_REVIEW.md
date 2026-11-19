# Author answer key

## Training scenarios

| Scenario | Attributes (r,p,d,s,v) | Required checks | Defective materials | Correct decision |
|---|---|---|---|---|
| T1 | (0,0,0,0,1) | AB | A | request_changes |
| T2 | (0,1,0,0,0) | AB | D | approve |
| T3 | (1,0,0,0,1) | ABC | C | request_changes |
| T4 | (1,1,0,0,1) | ABD | D | request_changes |
| T5 | (0,0,1,0,1) | AB | EX | approve |
| T6 | (0,0,2,0,0) | ABE | E | request_changes |
| T7 | (0,0,0,1,1) | ABF | F | request_changes |
| T8 | (1,1,2,1,1) | ABDEF | B | request_changes |
| T9 | (1,1,1,1,0) | ABDF | CE | approve |
| T10 | (0,1,2,1,1) | ABEF | DY | approve |

## Test answers

| Case | Required checks | Defective materials | Correct decision |
|---|---|---|---|
| Q01 | AB | A | request_changes |
| Q02 | ABF | E,X | approve |
| Q03 | ABE | D | approve |
| Q04 | ABEF | E | request_changes |
| Q05 | ABC | D,Y | approve |
| Q06 | ABCF | F | request_changes |
| Q07 | ABCE | C | request_changes |
| Q08 | ABCEF | D,X | approve |
| Q09 | ABD | D | request_changes |
| Q10 | ABDF | C,E | approve |
| Q11 | ABDE | F,Y | approve |
| Q12 | ABDEF | B | request_changes |
