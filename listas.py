frutas = ["maçã", "banana", "uva"] # índices: 0=maçã, 1=banana, 2=uva

print(frutas[0])
print(frutas[-1])
print(frutas[0:2])

frutas.append("pera")
print(frutas)

frutas.insert(1, "kiwi")
print(frutas)

frutas.remove("banana")
print(frutas)

print(len(frutas), sorted(frutas))
print(frutas)

print(frutas[1:3])
print(frutas[5:8])
