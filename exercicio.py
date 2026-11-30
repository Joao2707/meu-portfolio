# Exercicio 1
valores = [8, -2, 6, 3,-5]

soma = 0

for v in valores:
  if v > 0:
    soma += v
  else:
    soma -= v

print(soma)

# Exercicio 2
numeros = [4, 7, 4, 2, 7, 5, 2]

resultado = []

for n in numeros:
  if n not in resultado:
    resultado.append(n)

print(resultado)

# Exercicio 3
valores = [12, 5, -8, 7, 16, 9]

total = 0

for v in valores:
  if v % 2 == 0 and v % 4 == 0:
    total += v

  elif v % 2 == 0:
    total -= v

  elif v > 5:
    total += (-1) * v

  print(total)

# Exercicio 4
v = [2,4,6,8,10,12]

indice = len(v)//2

resultado = v[indice] + v[indice-1] + v[-1]

print(resultado)

# Exercicio 5
def f(n):

  if n == 0:
    return 2

  return n + f(n-1)

print(f(5))

# Exercicio 6
def calcula(lista):

  total = 0

  for i,v in enumerate(lista):

    if i % 2 == 0:
      total += v

    else:
      total -=v

    return total

  print(calcula([8,4,6,2,10,5]))

  # Exercicio 7
  lista = [3,6,9,12,15,18,21,24,27]
  meio = len(lista)//2
  resultado = lista[0]
  resultado += lista[meio]
  resultado += lista[-1]
  resultado *= 2
  print(resultado)

  # Exercicio 8
  def g(n):

    if n == 1:
      return 3

    return g(n-1) + n + 1

  print(g(6))

  # Exercicio 9
  def processa(lista):
    total = 0
    for i,v in enumerate(lista):
      if v % 2 == 0:
        if i % 2 == 0:
          total += v
        else:
          total -= v
      else:
        if v > 5:
          total += 2
    return total
  print(processa([8,5,6,3,10,7,4,9]))

  # Exercicio 10
  valores = [4,7,-8,12,5,-2,16,11]

  resultado = 0

  for i, v in enumerate(valores):

    if i % 2 == 0:

      if v > 0:

