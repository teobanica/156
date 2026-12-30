"""Certificates for nine index-one difference matrices. Run with Python 3.

Numerical designs from C. J. Colbourn and J. H. Dinitz (eds.), Handbook
of Combinatorial Designs, second edition, III.3, items 50, 52, 54, 56,
59, 67, 69, 72 and 75, via SageMath 10.10, sage.combinat.designs.database.
https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/designs/database.html

The Handbook seeds have been expanded and the matrices normalized here.
No SageMath installation or external data are required. The alphabet
indexes the elements of the indicated product of cyclic groups in
lexicographic order, last coordinate varying fastest. Rows zero and one
are the zero map and the identity map, respectively. All other rows are
listed, one permutation per line. Each fixes zero.
"""

from itertools import combinations, product

ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&()*+,-./"

DESIGNS = {
    21: ((21,), (
        "0JFCA1D29B3EK7I65G8H4",
        "0H6K3J7FBECI428D159GA",
        "0GD4CH26EIK8AF97J1B53",
        "057AKGFDI84936B2HJE1C",
    )),
    24: ((2, 2, 6), (
        "0N3AL7CBFM9JI41HKE6GD582",
        "065M7LICN4D3G982H1AFEKBJ",
        "07GEN43ADHK16IBJ5F9L8M2C",
        "0FN83J9IE56G4BCM1K72LDAH",
        "0D1L29F4G6HIAKM5CNJB7E38",
        "029BHKLNCE85MFJ3AG164ID7",
    )),
    28: ((2, 2, 7), (
        "0JOGD8PMC32LQB97HA6F4I5ENR1K",
        "0MRDB93JQ81PIG2O5NEHFC7A46KL",
        "0HN5IOM167BJFCRQ3EL2ADPG8K49",
        "0F9IC6JH5EQK71O8AMGP24LDR3NB",
    )),
    33: ((33,), (
        "0APFWLS5IN97V4RJHMTGQ6EB8C1KU3OD2",
        "0FBUO1T96EGJSQ2MVLDI4C8K3AR5HW7NP",
        "0LAO725WEP1CHUG9NQSV63FIKT48DRJBM",
        "086L2DWG3OMSF91ERJV7CQN4UBHA5IKPT",
    )),
    36: ((2, 2, 3, 3), (
        "0FU6CR39XWBQTHNZEK7VJ4SP1YM5DL2AI8GO",
        "0RX1SY2TZ3O64P75Q8LIUMJVNKW9FCAGDBHE",
        "0OC2QE1PDFLRHNTGMS39X5BZ4AYU6IW8KV7J",
        "0TJ4UN8YOC5MG6QB1IFZ7AR2EV3XKDSLHWP9",
        "0QZ8MV4IRL7CK3BP2GSA5XF1WE6N9YJHUODT",
        "0BM5DO7FKRQGWJ9YLEC8VH1XA3TPU2IZ4NS6",
        "0YH7WC5RAIDTPBXNFVU4QS2LZ6JEO19M8GK3",
    )),
    48: ((3, 2, 2, 2, 2), (
        "0GE9ADJ3F81HI2BCa7kgfj4dlhb65ceiKTWPQZUNXOLSVMRY",
        "0WH4CPe8UBFld73MbZS6EKhjJ9giaY1Rf5GLTODXVQcA2kIN",
        "0TdOPcS1lG8LK9HkXD2IJ3CWAQf54eRBhjV76UigNFZbaYEM",
        "08JZkU5DVlC491YI3LehcbOEadFPK2gfXQSA7HNiG6jMRWBT",
        "0iQajJb9TZ7hYEgKN4cMVlDUXHG3APOeCWFIR6f58LBdk2S1",
        "0fCJO7YB2TEdi5M9VkDXg6bK3lHWhQa81RNcjSGAPeFLU4ZI",
        "0dYMGaX6WK2bZ4IcLVg9FiPJeBNTRHDkS3fCAl5QhEU17O8j",
    )),
    51: ((51,), (
        "0DPRj8iFEYCKnS9MWkmI1f4eZLUGBlAoX35JTgN2VdHba7h6OQc",
        "0SLG7EaM95n1QBY4XhOmDdjVJfAWK6Cc3R8IlHePo2kgTFbiZUN",
        "0BfWF9T4Y8QDUK5j3bZOS27oIdCX1inNRGEm6kVLcPhHlMgaJAe",
        "0KdXMYlj5EUSA187RgJZBPFcm2n3DaQeGW9OihofNLbk64HTICV",
    )),
    55: ((55,), (
        "02dVXAmDfNIFp6PZ1TocBkhLR8a3qJlSYC9iH5QsKUn4ebWEg7jMOGr",
        "0dsSCIg6ULoZMm8i2JjQFW4k3fHVOcEq9pNeTAarBl7XK5YPnDbhR1G",
        "0srqponmlkjihgfedcbaZYXWVUTSRQPONMLKJIHGFEDCBA987654321",
        "0rGOMj7gEWbe4nUKsQ5Hi9CYSlJq3a8RLhkBcoT1ZP6pFINfDmAXVd2",
        "0G1RhbDnPY5KX7lBraATeNp9qEcOVHf3k4WFQjJ2i8mMZoLU6gICSsd",
    )),
    75: ((3, 5, 5), (
        "0lv7$S#D%6*J,CYKqIZ+wOfp1mHo&dNu-eT!rkU4xRa5)XgB/yj(P8A.VEGQbFMWsL3cth9izn2",
        "0!mAT.YLZBe7kMxIW8%QhJpb4yNi+69PuH,a(3vFrE)1lKsCX$#*DndoOUj/5fVtzRg&-GSqw2c",
        "04*2QGuJhH.6U98NlLKydDCqAt+Ojr!Bb%-3Tv$sf/p&Fz)w7XR5c#nMPoaig(SVExem1YWZIk,",
        "0kUpdhR.VMn%SJZ!jBWfg8TcxKbNAtYF7qHC4/EQL&6m9#3e1Iyri2o+aO-vXG*s(Dz,$Pw)ul5",
        "0(Aihz9cbO3WVItQPCsMn6.Gjkp%1E+$K8ewJ2d*DLX#qFRv,7/SayBlUx5)Tr4!f-NuZmHoYg&",
        "0OCr-MAp+3Ds.1Kq,4NB/2LEo!Ylu)Wjx&ymv*#Ut(zXk%$Vnw9ZhTGcfRJ7iPH5aSF8dgI6beQ",
    )),
}


def check(m, moduli, permutations):
    group = list(product(*(range(n) for n in moduli)))
    if len(group) != m:
        raise ValueError("unexpected group order")
    decode = dict(zip(ALPHABET, group))
    rows = [[group[0]] * m, group]
    for line in permutations:
        if len(line) != m or line[0] != "0":
            raise ValueError("unnormalized row")
        rows.append([decode[symbol] for symbol in line])
    for i, j in combinations(range(len(rows)), 2):
        differences = {
            tuple((u - v) % n for u, v, n in zip(a, b, moduli))
            for a, b in zip(rows[i], rows[j])
        }
        if differences != set(group):
            raise ValueError((m, i, j, "difference is not a permutation"))
    k = len(rows)
    print("order", m, "group", moduli, "rows", k, "pairs", k * (k - 1) // 2, "OK")


if __name__ == "__main__":
    for m in sorted(DESIGNS):
        check(m, *DESIGNS[m])

