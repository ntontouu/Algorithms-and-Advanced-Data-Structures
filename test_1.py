from ntontouu1 import BloomFilter, CBF


def main():
    words = ["apple", "banana", "cherry"] #ΛΕΞΕΙΣ ΓΙΑ ΤΕΣΤ
#ΔΟΚΙΜΗ ΣΤΟ ΑΠΛΟ
    print("=== 1. Απλό Bloom Filter ===")
    bf = BloomFilter(m=1000, k=3)
    for w in words:
        bf.insert(w)
#ΕΛΕΓΧΟΣ ΟΤΙ ΒΛΕΠΕΙ ΑΥΤΑ ΠΟΥ ΕΙΝΑΙ ΟΝΤΩΣ ΜΕΣΑ ΚΑΙ ΟΧΙ ΑΥΤΟ ΠΟΥ ΔΕΝ
    print("query('apple') :", bf.query("apple"))#ΑΛΗΘΕΣ
    print("query('banana'):", bf.query("banana"))#ΑΛΗΘΕΣ
    print("query('grape') :", bf.query("grape"))#ΨΕΥΔΕΣ
#ΔΟΚΙΜΗ ΣΤΟ ΑΛΛΟ
    print("\n=== 2. Counting Bloom Filter (CBF) ===")
    cbf = CBF(m=1000, k=3)
    for w in words:
        cbf.insert(w)
#ΤΣΕΚΑΡΩ ΟΤΙ ΕΙΝΑΙ ΜΕΣΑ ΠΡΙΝ ΣΒΗΣΩ
    print("query('apple') πριν τη διαγραφή :", cbf.query("apple"))#ΑΛΗΘΕΣ
    cbf.delete("apple")#ΒΒΓΑΙΝΕΙ ΜΟΝΟ ΤΟ ΜΗΛΟ
    print("query('apple') μετά τη διαγραφή :", cbf.query("apple"))#ΨΕΥΔΕΣ
    print("query('banana') μετά τη διαγραφή:", cbf.query("banana"))#ΑΛΗΘΕΣ
    print("query('cherry') μετά τη διαγραφή:", cbf.query("cherry"))#ΑΛΗΘΕΣ


if __name__ == "__main__":
    main()