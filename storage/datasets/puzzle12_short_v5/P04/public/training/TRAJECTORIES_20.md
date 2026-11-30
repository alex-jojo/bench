# P04 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g3] B[g2] C[g3] D[g1] E[g3] F[g2] G[g1] H[g2] I[g1]

## H01

Start 101010110. Goal 110000101. Budget 4.

- 101010110 click H gives 101010101.
- 101010101 click E gives 101100101.
- 101100101 click C gives 110100101.
- 110100101 click D gives 110000101.

Terminal reward 1.

## H02

Start 100101101. Goal 111001010. Budget 4.

- 100101101 click H gives 100101110.
- 100101110 click D gives 100001110.
- 100001110 click B gives 111001110.
- 111001110 click G gives 111001010.

Terminal reward 1.

## H03

Start 010110000. Goal 001101100. Budget 7.

- 010110000 click E gives 010000000.
- 010000000 click B gives 001000000.
- 001000000 click F gives 001001000.
- 001001000 click D gives 001101000.
- 001101000 click E gives 001011000.
- 001011000 click I gives 001011001.
- 001011001 click G gives 001011101.

Terminal reward 0.

## H04

Start 010100001. Goal 101011010. Budget 5.

- 010100001 click B gives 001100001.
- 001100001 click F gives 001101001.
- 001101001 click I gives 001101000.
- 001101000 click G gives 001101100.
- 001101100 click D gives 001001100.

Terminal reward 0.

## H05

Start 110010111. Goal 101110010. Budget 6.

- 110010111 click F gives 110011111.
- 110011111 click B gives 101011111.
- 101011111 click F gives 101010111.
- 101010111 click D gives 101110111.
- 101110111 click F gives 101111111.
- 101111111 click C gives 110111111.

Terminal reward 0.

## H06

Start 010101101. Goal 001000001. Budget 8.

- 010101101 click D gives 010001101.
- 010001101 click F gives 010000101.
- 010000101 click H gives 010000110.
- 010000110 click I gives 010000111.
- 010000111 click B gives 001000111.
- 001000111 click A gives 101000111.
- 101000111 click I gives 101000110.
- 101000110 click D gives 101100110.

Terminal reward 0.

## H07

Start 000000011. Goal 100110001. Budget 8.

- 000000011 click D gives 000100011.
- 000100011 click H gives 000100000.
- 000100000 click A gives 100100000.
- 100100000 click D gives 100000000.
- 100000000 click F gives 100001000.
- 100001000 click E gives 100111000.
- 100111000 click I gives 100111001.
- 100111001 click F gives 100110001.

Terminal reward 1.

## H08

Start 011011001. Goal 000001110. Budget 5.

- 011011001 click G gives 011011101.
- 011011101 click E gives 011101101.
- 011101101 click I gives 011101100.
- 011101100 click E gives 011011100.
- 011011100 click B gives 000011100.

Terminal reward 0.

## H09

Start 100001000. Goal 000000101. Budget 6.

- 100001000 click I gives 100001001.
- 100001001 click F gives 100000001.
- 100000001 click C gives 111000001.
- 111000001 click G gives 111000101.
- 111000101 click B gives 100000101.
- 100000101 click A gives 000000101.

Terminal reward 1.

## H10

Start 101101111. Goal 010011110. Budget 6.

- 101101111 click H gives 101101100.
- 101101100 click I gives 101101101.
- 101101101 click C gives 110101101.
- 110101101 click H gives 110101110.
- 110101110 click A gives 010101110.
- 010101110 click E gives 010011110.

Terminal reward 1.

## H11

Start 110111101. Goal 001001111. Budget 5.

- 110111101 click C gives 101111101.
- 101111101 click A gives 001111101.
- 001111101 click E gives 001001101.
- 001001101 click H gives 001001110.
- 001001110 click I gives 001001111.

Terminal reward 1.

## H12

Start 001101001. Goal 010000010. Budget 6.

- 001101001 click I gives 001101000.
- 001101000 click G gives 001101100.
- 001101100 click I gives 001101101.
- 001101101 click C gives 010101101.
- 010101101 click H gives 010101110.
- 010101110 click I gives 010101111.

Terminal reward 0.

## H13

Start 000111001. Goal 111001100. Budget 7.

- 000111001 click E gives 000001001.
- 000001001 click F gives 000000001.
- 000000001 click G gives 000000101.
- 000000101 click A gives 100000101.
- 100000101 click C gives 111000101.
- 111000101 click F gives 111001101.
- 111001101 click I gives 111001100.

Terminal reward 1.

## H14

Start 100110001. Goal 000101100. Budget 8.

- 100110001 click F gives 100111001.
- 100111001 click B gives 111111001.
- 111111001 click F gives 111110001.
- 111110001 click D gives 111010001.
- 111010001 click E gives 111100001.
- 111100001 click I gives 111100000.
- 111100000 click F gives 111101000.
- 111101000 click H gives 111101011.

Terminal reward 0.

## H15

Start 001101111. Goal 010000100. Budget 8.

- 001101111 click G gives 001101011.
- 001101011 click I gives 001101010.
- 001101010 click F gives 001100010.
- 001100010 click D gives 001000010.
- 001000010 click C gives 010000010.
- 010000010 click G gives 010000110.
- 010000110 click H gives 010000101.
- 010000101 click I gives 010000100.

Terminal reward 1.

## H16

Start 010000000. Goal 101001011. Budget 4.

- 010000000 click I gives 010000001.
- 010000001 click B gives 001000001.
- 001000001 click G gives 001000101.
- 001000101 click F gives 001001101.

Terminal reward 0.

## H17

Start 010000111. Goal 101101100. Budget 7.

- 010000111 click C gives 001000111.
- 001000111 click F gives 001001111.
- 001001111 click D gives 001101111.
- 001101111 click H gives 001101100.
- 001101100 click D gives 001001100.
- 001001100 click A gives 101001100.
- 101001100 click D gives 101101100.

Terminal reward 1.

## H18

Start 101100101. Goal 001110010. Budget 5.

- 101100101 click E gives 101010101.
- 101010101 click H gives 101010110.
- 101010110 click G gives 101010010.
- 101010010 click A gives 001010010.
- 001010010 click D gives 001110010.

Terminal reward 1.

## H19

Start 100000111. Goal 011000010. Budget 4.

- 100000111 click C gives 111000111.
- 111000111 click E gives 111110111.
- 111110111 click B gives 100110111.
- 100110111 click I gives 100110110.

Terminal reward 0.

## H20

Start 101011111. Goal 101000010. Budget 7.

- 101011111 click D gives 101111111.
- 101111111 click F gives 101110111.
- 101110111 click E gives 101000111.
- 101000111 click I gives 101000110.
- 101000110 click D gives 101100110.
- 101100110 click B gives 110100110.
- 110100110 click F gives 110101110.

Terminal reward 0.
