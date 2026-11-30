import random
import string
import sys
import time
from ntontouu1 import BloomFilter, CBF, optimal_k


def generate_datasets(n_insert=10_000, n_test=1_000, length=8):
    chars = string.ascii_letters

    inserted = set()
    while len(inserted) < n_insert:
        inserted.add("".join(random.choices(chars, k=length)))

    test_not_in = set()
    while len(test_not_in) < n_test:
        candidate = "".join(random.choices(chars, k=length))
        if candidate not in inserted:
            test_not_in.add(candidate)

    return list(inserted), list(test_not_in)


def main():
    n_elements = 10_000
    n_tests = 1_000
    m = 100_000 #ΜΕΣΑΙΟ ΜΕΓΕΘΟΣ ΠΙΝΑΚΑ ΓΙΑ ΤΗ ΣΥΓΚΡΙΣΗ
    k = optimal_k(m, n_elements)

    inserted_data, test_data = generate_datasets(n_elements, n_tests)

    bf = BloomFilter(m, k) #ΑΡΧΙΚΟΠΟΙΩ ΤΙΣ 3 ΔΟΜΕΣ ΠΟΥ ΘΑ ΚΟΝΤΡΑΡΩ
    cbf = CBF(m, k)
    py_set = set()

    #ΧΡΟΝΟΜΕΤΡΗΣΗ ΕΙΣΑΓΩΓΗΣ ΓΙΑ 10000 ΣΤΟΙΧΕΙΑ
    t0 = time.perf_counter()
    for item in inserted_data:
        bf.insert(item)
    bf_insert_time = time.perf_counter() - t0 #ΧΡΟΝΟΣ ΓΙΑ ΑΠΛΟ BLOOM

    t0 = time.perf_counter()
    for item in inserted_data:
        cbf.insert(item)
    cbf_insert_time = time.perf_counter() - t0 #ΧΡΟΝΟΣ ΓΙΑ ΤΟ ΑΛΛΟ

    t0 = time.perf_counter()
    for item in inserted_data:
        py_set.add(item)
    set_insert_time = time.perf_counter() - t0 #ΧΡΟΝΟΣ ΓΙΑ ΣΕΤ

    #ΧΡΟΝΟΜΕΤΡΗΣΗ ΑΝΑΖΗΤΗΣΗΣ ΓΙΑ 1000 ΜΗ ΕΙΣΗΓΜΕΝΑ ΣΤΟΙΧΕΙΑ
    t0 = time.perf_counter()
    for item in test_data:
        bf.query(item)
    bf_query_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    for item in test_data:
        cbf.query(item)
    cbf_query_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    for item in test_data:
        _ = item in py_set
    set_query_time = time.perf_counter() - t0

    #ΠΟΣΗ ΜΝΗΜΗ ΤΡΩΕΙ Η ΚΑΘΕ ΔΟΜΗ ΣΕ BYTES
    bf_mem = sys.getsizeof(bf.bit_array)
    cbf_mem = sys.getsizeof(cbf.counters)
    set_mem = sys.getsizeof(py_set) + sum(sys.getsizeof(x) for x in py_set) #ΣΤΟ ΣΕΤ ΜΠΑΙΝΕΙ ΚΑΙ ΤΟ ΜΕΓΕΘΟΣ ΤΩΝ ΙΔΙΩΝ ΤΩΝ ΣΤΡΙΝΓΚΣ ΓΤ ΤΑ ΚΡΑΤΑΕΙ ΟΛΑ ΜΕΣΑ

    print(f"Σύγκριση για n={n_elements}, m={m}, k={k}\n")
    print(f"{'Δομή':<15} | {'Εισαγωγή (s)':>13} | {'Αναζήτηση (s)':>14} | {'Μνήμη (bytes)':>14}")
    print("-" * 66)
    print(f"{'BloomFilter':<15} | {bf_insert_time:>13.6f} | {bf_query_time:>14.6f} | {bf_mem:>14,}")
    print(f"{'CBF':<15} | {cbf_insert_time:>13.6f} | {cbf_query_time:>14.6f} | {cbf_mem:>14,}")
    print(f"{'Python set':<15} | {set_insert_time:>13.6f} | {set_query_time:>14.6f} | {set_mem:>14,}")
#ΟΛΑ ΤΑ ΝΟΥΜΕΡΑ ΣΕ ΛΕΞΙΚΟ ΓΙΑ ΝΑ ΤΑ ΤΡΑΒΗΞΕΙ ΤΟ ΒΙΣ
    return {
        "structures": ["BloomFilter", "CBF", "Python set"],
        "insert_times": [bf_insert_time, cbf_insert_time, set_insert_time],
        "query_times": [bf_query_time, cbf_query_time, set_query_time],
        "memory_bytes": [bf_mem, cbf_mem, set_mem],
    }

if __name__ == "__main__":
    main()