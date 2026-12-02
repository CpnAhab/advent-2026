from collections import Counter
import heapq
import math
from helpers import read_text

def main():
    ids = Counter()
    for l in read_text():
        ids[int(l)] += 1

    # heapq implementation
    print(math.prod(heapq.nlargest(3, ids, key=ids.get)))
    print(math.prod(heapq.nsmallest(3, ids, key=ids.get)))

    # Counter implementation
    print(math.prod(map(lambda x: x[0], ids.most_common(3))))
    print(math.prod(map(lambda x: x[0], ids.most_common()[-3:])))

if __name__ == "__main__":
    main()