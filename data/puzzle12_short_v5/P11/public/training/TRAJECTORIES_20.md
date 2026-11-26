# P11 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g1] C[g2] D[g2] E[g2] F[g1] G[g1] H[g3] I[g3]

## H01

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click C gives 110100000.
- 110100000 click B gives 100100000.
- 100100000 click D gives 100000000.
- 100000000 click F gives 100001001.

Terminal reward 1.

## H02

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click B gives 101100000.
- 101100000 click D gives 101000000.
- 101000000 click I gives 101000001.
- 101000001 click C gives 100000001.
- 100000001 click F gives 100001001.

Terminal reward 1.

## H03

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click B gives 101100000.
- 101100000 click C gives 100100000.
- 100100000 click H gives 100100010.
- 100100010 click D gives 100000010.
- 100000010 click H gives 100000001.
- 100000001 click F gives 100001001.

Terminal reward 1.

## H04

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click I gives 111100001.
- 111100001 click D gives 111000001.
- 111000001 click B gives 101000001.
- 101000001 click A gives 011000001.
- 011000001 click C gives 010000001.
- 010000001 click A gives 100000001.
- 100000001 click F gives 100001001.

Terminal reward 1.

## H05

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click B gives 101100000.
- 101100000 click A gives 011100000.
- 011100000 click C gives 010100000.
- 010100000 click H gives 010100010.
- 010100010 click D gives 010000010.
- 010000010 click A gives 100000010.
- 100000010 click H gives 100000001.
- 100000001 click F gives 100001001.

Terminal reward 1.

## H06

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click C gives 110100000.
- 110100000 click F gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click B gives 100001001.

Terminal reward 1.

## H07

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click A gives 011100000.
- 011100000 click F gives 011101001.
- 011101001 click D gives 011001001.
- 011001001 click A gives 101001001.
- 101001001 click C gives 100001001.

Terminal reward 1.

## H08

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click C gives 110100000.
- 110100000 click A gives 010100000.
- 010100000 click I gives 010100001.
- 010100001 click D gives 010000001.
- 010000001 click A gives 100000001.
- 100000001 click F gives 100001001.

Terminal reward 1.

## H09

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click A gives 011100000.
- 011100000 click I gives 011100001.
- 011100001 click D gives 011000001.
- 011000001 click F gives 011001001.
- 011001001 click A gives 101001001.
- 101001001 click C gives 100001001.

Terminal reward 1.

## H10

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click B gives 101100000.
- 101100000 click D gives 101000000.
- 101000000 click F gives 101001001.
- 101001001 click A gives 011001001.
- 011001001 click E gives 011011001.
- 011011001 click C gives 010011001.
- 010011001 click B gives 000001001.
- 000001001 click A gives 100001001.

Terminal reward 1.

## H11

Start 111100000. Goal 100001001. Budget 4.

- 111100000 click C gives 110100000.
- 110100000 click A gives 010100000.
- 010100000 click A gives 100100000.
- 100100000 click C gives 101100000.

Terminal reward 0.

## H12

Start 111100000. Goal 100001001. Budget 5.

- 111100000 click I gives 111100001.
- 111100001 click C gives 110100001.
- 110100001 click I gives 110100000.
- 110100000 click F gives 110101001.
- 110101001 click G gives 110101101.

Terminal reward 0.

## H13

Start 111100000. Goal 100001001. Budget 6.

- 111100000 click B gives 101100000.
- 101100000 click A gives 011100000.
- 011100000 click C gives 010100000.
- 010100000 click A gives 100100000.
- 100100000 click H gives 100100010.
- 100100010 click A gives 010100010.

Terminal reward 0.

## H14

Start 111100000. Goal 100001001. Budget 7.

- 111100000 click E gives 111110000.
- 111110000 click I gives 111110001.
- 111110001 click F gives 111111001.
- 111111001 click D gives 111011001.
- 111011001 click C gives 110011001.
- 110011001 click A gives 010011001.
- 010011001 click A gives 100011001.

Terminal reward 0.

## H15

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click I gives 111100001.
- 111100001 click D gives 111000001.
- 111000001 click G gives 111000101.
- 111000101 click C gives 110000101.
- 110000101 click H gives 110000110.
- 110000110 click F gives 110001111.
- 110001111 click I gives 110001110.
- 110001110 click D gives 110101110.

Terminal reward 0.

## H16

Start 111100000. Goal 100001001. Budget 4.

- 111100000 click I gives 111100001.
- 111100001 click E gives 111110001.
- 111110001 click A gives 011110001.
- 011110001 click B gives 001100001.

Terminal reward 0.

## H17

Start 111100000. Goal 100001001. Budget 5.

- 111100000 click B gives 101100000.
- 101100000 click B gives 111110000.
- 111110000 click I gives 111110001.
- 111110001 click D gives 111010001.
- 111010001 click E gives 111000001.

Terminal reward 0.

## H18

Start 111100000. Goal 100001001. Budget 6.

- 111100000 click I gives 111100001.
- 111100001 click E gives 111110001.
- 111110001 click D gives 111010001.
- 111010001 click B gives 101000001.
- 101000001 click F gives 101001001.
- 101001001 click F gives 101000000.

Terminal reward 0.

## H19

Start 111100000. Goal 100001001. Budget 7.

- 111100000 click I gives 111100001.
- 111100001 click C gives 110100001.
- 110100001 click A gives 010100001.
- 010100001 click D gives 010000001.
- 010000001 click A gives 100000001.
- 100000001 click C gives 101000001.
- 101000001 click H gives 101000010.

Terminal reward 0.

## H20

Start 111100000. Goal 100001001. Budget 8.

- 111100000 click C gives 110100000.
- 110100000 click I gives 110100001.
- 110100001 click A gives 010100001.
- 010100001 click C gives 011100001.
- 011100001 click F gives 011101001.
- 011101001 click B gives 001101001.
- 001101001 click E gives 001111001.
- 001111001 click G gives 001111101.

Terminal reward 0.
