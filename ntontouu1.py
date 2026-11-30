import math
import mmh3
from bitarray import bitarray


def optimal_k(m, n):
    return max(1, round((m / n) * math.log(2)))#ΚΛΤΡΣ ΑΡΙΘΜΟΣ ΗΑΣΗ ΣΥΝΑΡΤΗΣΕΩΝ ΒΑΣΗ ΤΥΠΟΥ, ΤΟ 1 ΓΙΑ ΝΑ ΜΗΝΝ ΠΕΣΕΙ ΣΤΟ 0

#ΑΠΛΟ ΦΙΛΤΡΟ
class BloomFilter:
    def __init__(self, m, k):
        self.m = m #ΜΕΓΕΘΟΣ ΠΙΝΑΚΑ ΣΕ ΜΠΙΤΣ
        self.k = max(1, k) #ΠΟΣΑ ΧΑΣ ΘΑ ΤΡΕΞΟΥΝ ΤΟΥΛΑΧΙΣΤΟΝ 1
        self.bit_array = bitarray(self.m) #ΠΙΝΑΚΑΣ ΜΕ ΜΠΙΤΣ ΓΙΑ ΝΑ ΤΡΕΩΕΙ ΛΙΓΟΤΕΡΗ ΜΝΗΜΗ
        self.bit_array.setall(0) #0 ΟΛΑ ΣΤΗΝ ΑΡΧΗ

    def hashes(self, item):
        for seed in range(self.k): #Κ ΘΕΣΕΙΣ ΣΤΟΝ ΠΙΝΑΚΑ ΜΕ ΜΟΥΡΜΟΥΡ ΜΕ ΑΛΛΑΓΗ ΣΠΟΡΟΥ ΚΑΘΕ ΦΟΡΑ
            yield mmh3.hash(item, seed, signed=False) % self.m #ΜΟΔ Μ ΓΙΑ ΝΑ ΕΙΝΑΙ ΕΝΤΟΣ ΟΡΙΟΥ

    def insert(self, item): #ΣΤΟΧΕΙΟ ΜΕΣΑ, ΑΝΑΒΕΙ ΣΕ 1 ΑΝΤΙΣΤΟΙΧΑ ΜΠΙΤ
        for idx in self.hashes(item):
            self.bit_array[idx] = 1

    def query(self, item):#ΒΛΠΕΩ ΑΜΑ ΕΙΝΑΙ ΜΕΣΑ, ΑΝ ΕΣΤΩ ΚΑΙ ΑΝ 0 ΤΟΤΕ ΣΙΓΟΥΡΑ ΔΕΝ ΕΙΝΑΙ
        return all(self.bit_array[idx] for idx in self.hashes(item))

#ΦΙΛΤΡΟ ΜΕ ΜΕΤΡΗΤΕΣ
class CBF:
    def __init__(self, m, k, max_count=15):
        if not (1 <= max_count <= 255):  #ΕΛΕΓΧΟΣ ΓΙΑΤΙ ΤΟ ΜΠΙΤΑΡΕΙ ΧΩΡΑΕΙ ΜΕΧΡΙ 255
            raise ValueError("Το max_count πρέπει να είναι από 1 έως 255.")
        self.m = m
        self.k = max(1, k)
        self.max_count = max_count  #15 ΓΙΑ ΝΑ ΚΑΝΕΙ ΟΤΙ ΕΙΝΑΙ 4ΜΠΙΤ ΜΕΤΡΗΤΗΣ ΚΑΙ ΝΑ ΜΗΝ ΚΑΝΕΙ ΥΠΕΡΧΙΛΗΣΗ
        self.counters = bytearray(self.m)  #ΠΙΝΑΚΑΣ ΜΕΤΡΗΤΩΝ ΑΡΧΙΚΑ ΟΛΑ 0

    def hashes(self, item):#ΒΓΑΖΕΙ Κ ΔΕΙΚΤΕς
        for seed in range(self.k):
            yield mmh3.hash(item, seed, signed=False) % self.m

    def insert(self, item):#+1 ΣΤΟΥΣ ΜΕΤΡΗΤΕΣ
        for idx in self.hashes(item):
            if self.counters[idx] < self.max_count:
                self.counters[idx] += 1

    def query(self, item):#ΒΛΕΠΩ ΑΜΑ ΕΙΝΑΙ ΜΕΣΑ
        return all(self.counters[idx] > 0 for idx in self.hashes(item))

    def delete(self, item):#ΕΙΝΑΙ ΟΝΤΩΣ ΜΕΣΑ ? ΓΙΑ ΝΑ ΜΗΝ ΧΑΛΑΣΩ ΤΟΥΣ ΑΛΛΟΥΣ ΜΕΤΡΗΤΕΣ
        if not self.query(item):
            return False#-1 ΜΕΤΡΗΤΕΣ ΓΙΑ ΝΑ ΦΥΓΕΙ Η ΛΕΞΗ
        for idx in self.hashes(item):
            if self.counters[idx] > 0:
                self.counters[idx] -= 1
        return True