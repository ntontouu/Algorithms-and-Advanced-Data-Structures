import json
import math
import random
import string
import matplotlib.pyplot as plt
from ntontouu1 import BloomFilter, optimal_k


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


def make_plot(m, m_results, n_elements, k_opt=None):
    ks = [d["k"] for d in m_results]
    fp_exp = [d["fp_exp"] for d in m_results]
    fp_theory = [d["fp_theory"] for d in m_results]

    plt.figure(figsize=(10, 6))
    plt.plot(
        ks,
        fp_exp,
        marker="o",
        label=f"m = {m:,} (Πειραματικό)",
    )
    plt.plot(
        ks,
        fp_theory,
        linestyle="--",
        color="red",
        alpha=0.75,
        label=f"m = {m:,} (Θεωρητικό)",
    )

    if k_opt is not None:
        plt.axvline(
            x=k_opt,
            linestyle=":",
            color="blue",
            alpha=0.7,
            label=f"Βέλτιστο k ≈ {k_opt}",
        )

    plt.title(
        f"Μεταβολή False Positive Rate σε συνάρτηση με το k "
        f"(m = {m:,}, n = {n_elements:,})"
    )
    plt.xlabel("Αριθμός συναρτήσεων κατακερματισμού (k)")
    plt.ylabel("False Positive Rate (%)")
    plt.grid(True, linestyle="-", alpha=0.4)
    plt.legend(fontsize=9)
    plt.tight_layout()
    plt.show()


def main():
    n_elements = [0.1, 0.25, 0.50]
    n_tests = [0.1, 0.25, 0.50]

    results1 = []
    sweep_m_values = [50_000, 100_000]

    for m in sweep_m_values:
        for n_elem in [x*m for x in n_elements]:
            k1 = optimal_k(m, n_elem)
            
            for n_tst in [x*n_elem for x in n_tests]:
                m_group = []
                inserted_data, test_data = generate_datasets(n_elem, n_tst)
                print(f"Εισαγωγή {n_elem} στοιχείων | Έλεγχος {n_tst} μη εισηγμένων στοιχείων\n")
                print(f"{'m':>8} | {'k':>3} | {'False Positives':>15} | {'Πειραματικό':>11} | {'Θεωρητικό':>10}")
                print("-" * 60)
                for k in range(max(k1 - 10, 1), k1+5):
                    bf = BloomFilter(m, k)
                    for item in inserted_data:
                        bf.insert(item)
        
                    fp_count = sum(1 for item in test_data if bf.query(item))
                    fp_exp = (fp_count / n_tst) * 100
                    fp_theory = ((1 - math.exp(-k * n_elem / m)) ** k) * 100
        
                    print(f"{m:>8} | {k:>3} | {fp_count:>10}/{n_tst:<4} | {fp_exp:>10.2f}% | {fp_theory:>9.2f}%")
                    entry = {"m": m, "k": k, "fp_exp": fp_exp, "fp_theory": fp_theory}
                    results1.append(entry)
                    m_group.append(entry)
    
                make_plot(m, m_group, n_elem, k_opt=k1)

    
    with open("results1.json", "w", encoding="utf-8") as f:
        json.dump(results1, f, ensure_ascii=False, indent=2)

    return results1


if __name__ == "__main__":
    main()