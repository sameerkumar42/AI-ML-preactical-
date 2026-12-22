"""Confidence-factor reasoning with a simple MYCIN-style combination."""
def combine(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0: return cf1 + cf2 * (1 - cf1)
    if cf1 <= 0 and cf2 <= 0: return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

if __name__ == "__main__":
    # Two independent rules support the same hypothesis.
    cf = combine(.70, .60)
    print(f"Combined confidence that the battery is faulty: {cf:.2f} ({cf:.0%})")
