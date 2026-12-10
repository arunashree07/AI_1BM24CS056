import itertools

class Expr:
    def __invert__(self): return Not(self)
    def __and__(self, other): return And(self, other)
    def __or__(self, other): return Or(self, other)
    def __rshift__(self, other): return Implies(self, other)

class Var(Expr):
    def __init__(self, name): self.name = name
    def eval(self, model): return model[self.name]
    def vars(self): return {self.name}
    def __repr__(self): return self.name

class Not(Expr):
    def __init__(self, p): self.p = p
    def eval(self, model): return not self.p.eval(model)
    def vars(self): return self.p.vars()
    def __repr__(self): return f"~{self.p}"

class And(Expr):
    def __init__(self, p, q): self.p, self.q = p, q
    def eval(self, model): return self.p.eval(model) and self.q.eval(model)
    def vars(self): return self.p.vars() | self.q.vars()
    def __repr__(self): return f"({self.p} & {self.q})"

class Or(Expr):
    def __init__(self, p, q): self.p, self.q = p, q
    def eval(self, model): return self.p.eval(model) or self.q.eval(model)
    def vars(self): return self.p.vars() | self.q.vars()
    def __repr__(self): return f"({self.p} | {self.q})"

class Implies(Expr):
    def __init__(self, p, q): self.p, self.q = p, q
    def eval(self, model): return (not self.p.eval(model)) or self.q.eval(model)
    def vars(self): return self.p.vars() | self.q.vars()
    def __repr__(self): return f"({self.p} >> {self.q})"

def is_tautology(expr):
    variables = list(expr.vars())
    for values in itertools.product([False, True], repeat=len(variables)):
        model = dict(zip(variables, values))
        if not expr.eval(model):
            return False
    return True

P, Q = Var("P"), Var("Q")
modus_ponens = ((P >> Q) & P) >> Q
print(f"Formula: {modus_ponens}")
print(f"Is Tautology: {is_tautology(modus_ponens)}")
