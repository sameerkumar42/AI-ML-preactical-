"""Min-Max scaling and standardization using Python lists."""
def normalize(values):
    lo, hi = min(values), max(values)
    mean = sum(values)/len(values)
    variance = sum((x-mean)**2 for x in values)/len(values)
    sd = variance**.5
    return [(x-lo)/(hi-lo) if hi != lo else 0 for x in values], [(x-mean)/sd if sd else 0 for x in values]
if __name__ == "__main__":
    values = [45, 60, 75, 90, 100]
    mm, z = normalize(values)
    print("Original:       ", values)
    print("Min-Max scaled: ", [round(x,3) for x in mm])
    print("Standardized:   ", [round(x,3) for x in z])
