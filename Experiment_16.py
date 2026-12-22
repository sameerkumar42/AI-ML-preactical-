"""Semantic network with forward chaining."""
network = {"Tweety": {"is_a": "Bird"}, "Bird": {"is_a": "Animal", "can": "fly"},
           "Penguin": {"is_a": "Bird", "cannot": "fly"}, "Pingu": {"is_a": "Penguin"}}

def infer_facts(graph):
    facts = {(entity, relation, value) for entity, props in graph.items() for relation, value in props.items()}
    changed = True
    while changed:
        changed = False
        for entity, relation, parent in list(facts):
            if relation == "is_a":
                for _, inherited_relation, value in list(facts):
                    if _ == parent and inherited_relation != "is_a":
                        fact = (entity, inherited_relation, value)
                        if fact not in facts:
                            facts.add(fact); changed = True
    return sorted(facts)

if __name__ == "__main__":
    for fact in infer_facts(network): print(fact)
