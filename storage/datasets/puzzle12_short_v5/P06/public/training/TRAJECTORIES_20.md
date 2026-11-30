# P06 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g3] C[g2] D[g3] E[g1] F[g3] G[g1] H[g2] I[g1]

## H01

Start 101010111. Goal 011110001. Budget 6.

- 101010111 click C gives 110010111.
- 110010111 click G gives 110010001.
- 110010001 click D gives 110110001.
- 110110001 click C gives 101110001.
- 101110001 click B gives 111110001.
- 111110001 click A gives 011110001.

Terminal reward 1.

## H02

Start 000111110. Goal 001000101. Budget 7.

- 000111110 click C gives 011111110.
- 011111110 click G gives 011111000.
- 011111000 click B gives 001111000.
- 001111000 click D gives 001011000.
- 001011000 click E gives 001000010.
- 001000010 click I gives 001000011.
- 001000011 click A gives 101000011.

Terminal reward 0.

## H03

Start 011011001. Goal 001011011. Budget 5.

- 011011001 click B gives 001011001.
- 001011001 click E gives 001000011.
- 001000011 click G gives 001000101.
- 001000101 click H gives 001010011.
- 001010011 click F gives 001011011.

Terminal reward 1.

## H04

Start 110000110. Goal 111101010. Budget 5.

- 110000110 click B gives 100000110.
- 100000110 click C gives 111000110.
- 111000110 click E gives 111011100.
- 111011100 click D gives 111111100.
- 111111100 click H gives 111101010.

Terminal reward 1.

## H05

Start 100111111. Goal 111001101. Budget 6.

- 100111111 click A gives 000111111.
- 000111111 click I gives 000111110.
- 000111110 click C gives 011111110.
- 011111110 click I gives 011111111.
- 011111111 click A gives 111111111.
- 111111111 click F gives 111110111.

Terminal reward 0.

## H06

Start 001000110. Goal 001101001. Budget 4.

- 001000110 click I gives 001000111.
- 001000111 click F gives 001001111.
- 001001111 click D gives 001101111.
- 001101111 click G gives 001101001.

Terminal reward 1.

## H07

Start 111101010. Goal 100110111. Budget 4.

- 111101010 click E gives 111110000.
- 111110000 click G gives 111110110.
- 111110110 click C gives 100110110.
- 100110110 click I gives 100110111.

Terminal reward 1.

## H08

Start 001110011. Goal 001011000. Budget 5.

- 001110011 click E gives 001101001.
- 001101001 click G gives 001101111.
- 001101111 click C gives 010101111.
- 010101111 click A gives 110101111.
- 110101111 click E gives 110110101.

Terminal reward 0.

## H09

Start 011000000. Goal 110101110. Budget 8.

- 011000000 click I gives 011000001.
- 011000001 click D gives 011100001.
- 011100001 click F gives 011101001.
- 011101001 click B gives 001101001.
- 001101001 click G gives 001101111.
- 001101111 click C gives 010101111.
- 010101111 click A gives 110101111.
- 110101111 click I gives 110101110.

Terminal reward 1.

## H10

Start 011001010. Goal 101000000. Budget 7.

- 011001010 click A gives 111001010.
- 111001010 click H gives 111011100.
- 111011100 click E gives 111000110.
- 111000110 click B gives 101000110.
- 101000110 click I gives 101000111.
- 101000111 click G gives 101000001.
- 101000001 click I gives 101000000.

Terminal reward 1.

## H11

Start 100000111. Goal 001101111. Budget 7.

- 100000111 click B gives 110000111.
- 110000111 click C gives 101000111.
- 101000111 click A gives 001000111.
- 001000111 click E gives 001011101.
- 001011101 click F gives 001010101.
- 001010101 click D gives 001110101.
- 001110101 click G gives 001110011.

Terminal reward 0.

## H12

Start 010011001. Goal 101110111. Budget 5.

- 010011001 click C gives 001011001.
- 001011001 click H gives 001001111.
- 001001111 click E gives 001010101.
- 001010101 click F gives 001011101.
- 001011101 click I gives 001011100.

Terminal reward 0.

## H13

Start 001110001. Goal 001110011. Budget 4.

- 001110001 click F gives 001111001.
- 001111001 click H gives 001101111.
- 001101111 click D gives 001001111.
- 001001111 click F gives 001000111.

Terminal reward 0.

## H14

Start 001000111. Goal 001001100. Budget 4.

- 001000111 click I gives 001000110.
- 001000110 click G gives 001000000.
- 001000000 click B gives 011000000.
- 011000000 click F gives 011001000.

Terminal reward 0.

## H15

Start 100100010. Goal 010111011. Budget 8.

- 100100010 click D gives 100000010.
- 100000010 click F gives 100001010.
- 100001010 click E gives 100010000.
- 100010000 click A gives 000010000.
- 000010000 click D gives 000110000.
- 000110000 click I gives 000110001.
- 000110001 click A gives 100110001.
- 100110001 click F gives 100111001.

Terminal reward 0.

## H16

Start 101110100. Goal 000100110. Budget 7.

- 101110100 click C gives 110110100.
- 110110100 click E gives 110101110.
- 110101110 click F gives 110100110.
- 110100110 click G gives 110100000.
- 110100000 click A gives 010100000.
- 010100000 click B gives 000100000.
- 000100000 click G gives 000100110.

Terminal reward 1.

## H17

Start 111100011. Goal 010100000. Budget 8.

- 111100011 click E gives 111111001.
- 111111001 click H gives 111101111.
- 111101111 click C gives 100101111.
- 100101111 click H gives 100111001.
- 100111001 click D gives 100011001.
- 100011001 click I gives 100011000.
- 100011000 click G gives 100011110.
- 100011110 click C gives 111011110.

Terminal reward 0.

## H18

Start 111110001. Goal 110000111. Budget 8.

- 111110001 click G gives 111110111.
- 111110111 click I gives 111110110.
- 111110110 click B gives 101110110.
- 101110110 click I gives 101110111.
- 101110111 click D gives 101010111.
- 101010111 click C gives 110010111.
- 110010111 click G gives 110010001.
- 110010001 click H gives 110000111.

Terminal reward 1.

## H19

Start 111101000. Goal 110001100. Budget 6.

- 111101000 click F gives 111100000.
- 111100000 click B gives 101100000.
- 101100000 click H gives 101110110.
- 101110110 click D gives 101010110.
- 101010110 click E gives 101001100.
- 101001100 click C gives 110001100.

Terminal reward 1.

## H20

Start 101111100. Goal 010110101. Budget 6.

- 101111100 click E gives 101100110.
- 101100110 click D gives 101000110.
- 101000110 click H gives 101010000.
- 101010000 click A gives 001010000.
- 001010000 click G gives 001010110.
- 001010110 click A gives 101010110.

Terminal reward 0.
