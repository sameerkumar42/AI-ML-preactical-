"""Bayes' theorem for a diagnostic test."""
def bayes(prior, sensitivity, specificity):
    false_positive = 1 - specificity
    positive_rate = sensitivity * prior + false_positive * (1 - prior)
    posterior = sensitivity * prior / positive_rate if positive_rate else 0
    return positive_rate, posterior

if __name__ == "__main__":
    # Disease prevalence 1%, sensitivity 95%, specificity 90%.
    p_positive, p_disease_given_positive = bayes(.01, .95, .90)
    print(f"P(positive) = {p_positive:.4f}")
    print(f"P(disease | positive) = {p_disease_given_positive:.2%}")
