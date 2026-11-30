import matplotlib.pyplot as plt
from test_2 import main as run_test_2
from test_3 import main as run_test_3


def visualize_results():
    #ΤΡΕΧΩ ΤΑ ΠΕΙΡΑΜΑΤΑ ΚΑΙ ΠΑΙΡΝΩ ΚΑΤΕΥΘΕΙΑΝ ΤΑ ΝΟΥΜΕΡΑ ΤΟΥΣ
    fp_results = run_test_2()
    print()
    bench = run_test_3()
#ΕΤΟΙΜΑΖΩ ΤΙΣ ΛΙΣΤΕΣ ΓΙΑ ΤΑ ΓΡΑΦΗΜΑΤΑ
    m_labels = [f"{r['m']:,}\n(k={r['k']})" for r in fp_results]
    fp_experimental = [r["fp_exp"] for r in fp_results]
    fp_theoretical = [r["fp_theory"] for r in fp_results]

    structures = bench["structures"]
    insert_times = bench["insert_times"]
    query_times = bench["query_times"]
    memory_bytes = bench["memory_bytes"]
#3 ΓΡΑΦΗΜΑΤΑ ΔΙΠΛΑ ΔΙΠΛΑ
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle(
        "Αξιολόγηση Απόδοσης Bloom Filter & Counting Bloom Filter",
        fontsize=14,
        fontweight="bold",
        y=0.98,
    )

    #1ο ΓΡΑΦΗΜΑ - FALSE POSITIVES ΠΕΙΡΑΜΑ VS ΘΕΩΡΙΑ
    ax1 = axes[0]
    x1 = list(range(len(m_labels)))
    width1 = 0.35

    bars_exp = ax1.bar([i - width1 / 2 for i in x1], fp_experimental, width=width1, label="Πειραματικό", color="#e74c3c")
    bars_th = ax1.bar([i + width1 / 2 for i in x1], fp_theoretical, width=width1, label="Θεωρητικό", color="#34495e", alpha=0.85)

    ax1.set_title("Ποσοστό False Positives (%)")
    ax1.set_xlabel("Μέγεθος Πίνακα (m)")
    ax1.set_ylabel("False Positives (%)")
    ax1.set_xticks(x1)
    ax1.set_xticklabels(m_labels)
    ax1.set_ylim(0, max(fp_experimental + fp_theoretical) * 1.2) #ΚΕΝΟ ΠΑΝΩ ΓΙΑ ΝΑ ΧΩΡΑΝΕ ΤΑ ΝΟΥΜΕΡΑ
    ax1.legend()
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
#ΤΑ ΠΟΣΟΣΤΑ ΠΑΝΩ ΑΠΟ ΚΑΘΕ ΜΠΑΡΑ
    for bar in list(bars_exp) + list(bars_th):
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.2, f"{h:.2f}%", ha="center", va="bottom", fontsize=8.5)

    #2ο ΓΡΑΦΗΜΑ - ΧΡΟΝΟΙ ΕΙΣΑΓΩΓΗΣ ΚΑΙ ΑΝΑΖΗΤΗΣΗΣ
    ax2 = axes[1]
    x2 = [0, 1]
    width2 = 0.25
    colors_struct = ["#3498db", "#f39c12", "#7f8c8d"]

    bars_bf = ax2.bar([i - width2 for i in x2], [insert_times[0], query_times[0]], width=width2, label="BloomFilter", color=colors_struct[0])
    bars_cbf = ax2.bar(x2, [insert_times[1], query_times[1]], width=width2, label="CBF", color=colors_struct[1])
    bars_set = ax2.bar([i + width2 for i in x2], [insert_times[2], query_times[2]], width=width2, label="Python set", color=colors_struct[2])

    ax2.set_title("Χρόνος Εκτέλεσης (Δευτερόλεπτα)")
    ax2.set_ylabel("Χρόνος (s)")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(["Εισαγωγή (10k)", "Αναζήτηση (1k)"])
    ax2.set_ylim(0, max(insert_times + query_times) * 1.22)
    ax2.legend(loc="upper center", ncol=3, fontsize=8)
    ax2.legend()
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
#ΟΙ ΧΡΟΝΟΙ ΠΑΝΩ ΑΠΟ ΤΙΣ ΜΠΑΡΕΣ
    for group in (bars_bf, bars_cbf, bars_set):
        for bar in group:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + max(insert_times + query_times) * 0.02, f"{h:.4f}s", ha="center", va="bottom", fontsize=7.5)

    #3ο ΓΡΑΦΗΜΑ - ΠΟΣΗ ΜΝΗΜΗ ΤΡΩΕΙ Η ΚΑΘΕ ΔΟΜΗ
    ax3 = axes[2]
    total_mem = sum(memory_bytes)
    bars_mem = ax3.bar(structures, memory_bytes, color=colors_struct, width=0.55)

    ax3.set_title("Κατανάλωση Μνήμης (Bytes)")
    ax3.set_ylabel("Μνήμη (Bytes)")
    ax3.set_ylim(0, max(memory_bytes) * 1.18)
    ax3.grid(axis="y", linestyle="--", alpha=0.4)
#ΜΠΑΙΤΕΣ ΚΑΙ ΠΟΣΟΣΤΟ ΠΑΝΩ ΑΠΟ ΚΑΘΕ ΜΠΑΡΑ
    for bar in bars_mem:
        h = bar.get_height()
        pct = (h / total_mem) * 100
        ax3.text(bar.get_x() + bar.get_width() / 2, h + max(memory_bytes) * 0.02, f"{h:,} B\n({pct:.1f}%)", ha="center", va="bottom", fontsize=8.5)
#ΜΑΖΕΥΩ ΤΑ ΚΕΝΑ ΚΑΙ ΕΜΦΑΝΙΣΗ
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig("results.png", dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    visualize_results()