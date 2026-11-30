import math
import random
import string
from ntontouu1 import BloomFilter, optimal_k

#ΤΥΧΑΙΕΣ 8 ΛΕΞΕΙΣ
def generate_datasets(n_insert=10_000, n_test=1_000, length=8):
    chars = string.ascii_letters

    inserted = set() #ΣΥΝΟΛΟ ΜΕ 10000 ΜΟΝΑΔΙΚΕΣ ΛΕΞΕΙΣ ΠΟΥ ΘΑ ΜΠΟΥΝ ΣΤΟ ΦΙΛΤΡΟ
    while len(inserted) < n_insert:
        inserted.add("".join(random.choices(chars, k=length)))
#ΣΥΝΟΛΟ ΜΕ 1000 ΛΕΞΕΙΣ ΠΟΥ ΣΙΓΟΥΡΑ ΔΕΝ ΕΧΟΥΝ ΜΠΕΙ ΜΕΣΑ ΓΙΑ ΝΑ ΤΣΕΚΑΡΩ ΛΑΘΗ
    test_not_in = set()
    while len(test_not_in) < n_test:
        candidate = "".join(random.choices(chars, k=length))
        if candidate not in inserted: #ΜΗΝ ΤΥΧΕΙ ΚΑΙ ΠΕΣΕΙ ΙΔΙΑ ΛΕΞΗ
            test_not_in.add(candidate)

    return list(inserted), list(test_not_in)


def main():
    n_elements = 10_000 #ΠΟΣΑ ΜΕΣΑ
    n_tests = 1_000 #ΠΟΣΑ ΑΓΝΩΣΤΑ ΕΛΕΓΧΟΝΤΑΙ
    m_sizes = [50_000, 100_000, 200_000]

    inserted_data, test_data = generate_datasets(n_elements, n_tests)

    print(f"Εισαγωγή {n_elements} στοιχείων | Έλεγχος {n_tests} μη εισηγμένων στοιχείων\n")
    print(f"{'m':>8} | {'k':>3} | {'False Positives':>15} | {'Πειραματικό':>11} | {'Θεωρητικό':>10}")
    print("-" * 60)
    results = [] #ΓΙΑ ΒΙΣ
    for m in m_sizes:
        k = optimal_k(m, n_elements) #ΚΛΤΡΟ Κ ΓΙΑ ΑΥΤΟ ΤΟ Μ
        bf = BloomFilter(m, k)

        for item in inserted_data:
            bf.insert(item) #ΓΕΜΙΣΜΑ ΦΙΛΤΡΟΥ
#ΜΕΤΡΑΩ ΠΟΣΕΣ ΦΟΡΕΣ ΕΙΠΕ ΑΛΗΘΕΣ ΕΝΩ ΤΟ ΣΤΟΙΧΕΙΟ ΔΕΝ ΥΠΗΡΧΕ
        fp_count = sum(1 for item in test_data if bf.query(item))
        fp_exp = (fp_count / n_tests) * 100 #ΠΟΣΟΣΤΟ
        fp_theory = ((1 - math.exp(-k * n_elements / m)) ** k) * 100 #ΠΟΣΟΣΤΟ ΑΠΟ ΘΕΩΡΙΑ

        print(f"{m:>8} | {k:>3} | {fp_count:>10}/{n_tests:<4} | {fp_exp:>10.2f}% | {fp_theory:>9.2f}%")
        results.append({"m": m, "k": k, "fp_exp": fp_exp, "fp_theory": fp_theory})

    return results


if __name__ == "__main__":
    main()