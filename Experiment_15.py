"""Resolution and unification: prove Mortal(Socrates)."""

def unify(x, y, substitution=None):
    substitution = {} if substitution is None else substitution.copy()
    if x == y:
        return substitution
    if isinstance(x, str) and x.startswith("?"):
        substitution[x] = y
        return substitution
    if isinstance(y, str) and y.startswith("?"):
        substitution[y] = x
        return substitution
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):
        for a, b in zip(x[1:], y[1:]):
            substitution = unify(a, b, substitution)
            if substitution is None:
                return None
        return substitution
    return None

def apply(term, substitution):
    if isinstance(term, str) and term.startswith("?"):
        return apply(substitution[term], substitution) if term in substitution else term
    if isinstance(term, tuple):
        return (term[0], *(apply(x, substitution) for x in term[1:]))
    return term

def resolve(left, right):
    """Resolve complementary literals; literals are (negated, predicate, args...)."""
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if a[0] != b[0] and a[1] == b[1]:
                sub = {}
                for x, y in zip(a[2:], b[2:]):
                    sub = unify(x, y, sub)
                    if sub is None:
                        break
                if sub is not None:
                    return tuple(apply(lit, sub) for k, lit in enumerate(left) if k != i) + tuple(
                        apply(lit, sub) for k, lit in enumerate(right) if k != j)
    return None

if __name__ == "__main__":
    # ∀x Human(x) -> Mortal(x), Human(Socrates); negate the goal.
    clauses = [((True, "Human", "?x"), (False, "Mortal", "?x")),
               ((False, "Human", "Socrates"),), ((True, "Mortal", "Socrates"),)]
    resolvent = resolve(clauses[0], clauses[1])
    print("Unification and first resolvent:", resolvent)
    result = resolve(resolvent, clauses[2])
    print("Final resolvent:", result)
    print("Theorem proved:" if result == () else "Theorem not proved:", "Mortal(Socrates)")
