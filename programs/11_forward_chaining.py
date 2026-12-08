facts = {"American(Robert)", "Enemy(A,America)", "Owns(A,T1)", "Missile(T1)"}

while True:
    new = set()

    if "Missile(T1)" in facts and "Owns(A,T1)" in facts:
        new.add("Sells(Robert,T1,A)")

    if "Missile(T1)" in facts:
        new.add("Weapon(T1)")

    if "Enemy(A,America)" in facts:
        new.add("Hostile(A)")

    if all(f in facts for f in ["American(Robert)", "Weapon(T1)", "Sells(Robert,T1,A)", "Hostile(A)"]):
        new.add("Criminal(Robert)")

    if new.issubset(facts):
        break
    facts |= new

print(facts)
print("Robert is criminal:", "Criminal(Robert)" in facts)
