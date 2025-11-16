class Proposition:
    """Class to represent a simple proposition."""
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name

    def __hash__(self):
        return hash(self.name)

    def __eq__(self, other):
        return isinstance(other, Proposition) and self.name == other.name


class Not:
    """Class to represent the negation of a proposition."""
    def __init__(self, proposition):
        self.proposition = proposition

    def __repr__(self):
        return f"¬{self.proposition}"

    def __hash__(self):
        return hash(self.proposition) ^ 1  # Unique hash for negation.

    def __eq__(self, other):
        return isinstance(other, Not) and self.proposition == other.proposition


class And:
    """Class to represent a conjunction of propositions."""
    def __init__(self, *propositions):
        # allow passing either a single iterable or multiple args
        if len(propositions) == 1 and hasattr(propositions[0], "__iter__") and not isinstance(propositions[0], Proposition):
            self.propositions = tuple(propositions[0])
        else:
            self.propositions = tuple(propositions)

    def __repr__(self):
        return f"({' ∧ '.join(map(str, self.propositions))})"

    def __hash__(self):
        return hash(tuple(self.propositions))  # Unique hash based on its elements

    def __eq__(self, other):
        return isinstance(other, And) and self.propositions == other.propositions


class Or:
    """Class to represent a disjunction of propositions."""
    def __init__(self, *propositions):
        # allow passing either a single iterable or multiple args
        if len(propositions) == 1 and hasattr(propositions[0], "__iter__") and not isinstance(propositions[0], Proposition):
            self.propositions = tuple(propositions[0])
        else:
            self.propositions = tuple(propositions)

    def __repr__(self):
        return f"({' ∨ '.join(map(str, self.propositions))})"

    def __hash__(self):
        return hash(tuple(self.propositions))  # Unique hash based on its elements

    def __eq__(self, other):
        return isinstance(other, Or) and self.propositions == other.propositions


class KnowledgeBase:
    """Class to represent a knowledge base for propositional logic."""
    def __init__(self):
        self.knowledge_base = set()  # To store propositions
        self.rules = []  # To store rules for inference

    def add_proposition(self, proposition):
        """Add a new proposition to the knowledge base."""
        self.knowledge_base.add(proposition)
        print(f"Added proposition: {proposition}")

    def add_rule(self, premise, conclusion):
        """Add a rule to the knowledge base."""
        self.rules.append((premise, conclusion))
        print(f"Added rule: If {premise} then {conclusion}")

    def evaluate(self, proposition):
        """Evaluate a proposition based on the knowledge base."""
        if isinstance(proposition, Not):
            result = not self.evaluate(proposition.proposition)
            print(f"Evaluating NOT {proposition.proposition}: {result}")
            return result
        elif isinstance(proposition, And):
            results = [self.evaluate(p) for p in proposition.propositions]
            result = all(results)
            print(f"Evaluating {proposition}: {result} (Results: {results})")
            return result
        elif isinstance(proposition, Or):
            results = [self.evaluate(p) for p in proposition.propositions]
            result = any(results)
            print(f"Evaluating {proposition}: {result} (Results: {results})")
            return result
        else:  # It's a simple proposition
            result = proposition in self.knowledge_base
            print(f"Evaluating {proposition}: {result}")
            return result

    def infer(self):
        """Perform inference based on the current knowledge base and rules."""
        added = True
        while added:
            added = False
            for premise, conclusion in self.rules:
                if self.evaluate(premise) and conclusion not in self.knowledge_base:
                    self.knowledge_base.add(conclusion)
                    added = True
                    print(f"Inferred: {conclusion}")

    def show_knowledge(self):
        """Display the current knowledge base."""
        print("Current Knowledge Base:")
        for prop in self.knowledge_base:
            print(f" {prop}")


def main():
    logic_system = KnowledgeBase()
    # Creating propositions
    p_a = Proposition("A")
    p_b = Proposition("B")
    p_c = Proposition("C")
    p_d = Proposition("D")
    p_e = Proposition("E")
    p_f = Proposition("F")

    # Adding initial propositions
    logic_system.add_proposition(p_a)  # Proposition A is true
    logic_system.add_proposition(p_b)  # Proposition B is true

    # Adding rules with complex propositions
    # If A then C
    logic_system.add_rule(And(p_a), p_c)
    # If B then D
    logic_system.add_rule(And(p_b), p_d)
    # If C and D then E
    logic_system.add_rule(And(p_c, p_d), p_e)
    # If A or not B then E
    logic_system.add_rule(Or(p_a, Not(p_b)), p_e)
    # If C and not D then F
    logic_system.add_rule(And(p_c, Not(p_d)), p_f)

    # Perform inference
    logic_system.infer()

    # Show the current knowledge base
    logic_system.show_knowledge()


if __name__ == "__main__":
    main()
