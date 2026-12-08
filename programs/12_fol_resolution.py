from nltk.sem import Expression
from nltk.inference import ResolutionProver

read = Expression.fromstring

# Knowledge Base
kb = [
    read("all x.(food(x) -> likes(John,x))"),
    read("food(Apple)"),
    read("food(Vegetables)"),
    read("all x y.((eats(x,y) & -killed(x)) -> food(y))"),
    read("eats(Anil,Peanuts)"),
    read("alive(Anil)"),
    read("all x.(eats(Anil,x) -> eats(Harry,x))"),
    read("all x.(alive(x) -> -killed(x))"),
    read("all x.(-killed(x) -> alive(x))")
]

# Query
query = read("likes(John,Peanuts)")

# Resolution
print("Query proved:", ResolutionProver().prove(query, kb))
