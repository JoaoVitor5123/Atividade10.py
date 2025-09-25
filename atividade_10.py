# Atividade 10 – Conversão de Unidades
# Peça ao usuário um valor em metros.
# Converta e mostre o resultado em centímetros e milímetros.
metros = float(input("Coloque metros desejado: "))
centrímetros = metros * 100
milímetros = metros * 1000
print(f"Metros em centrímentos é: {centrímetros:.2f}")
print(f"Metros em milímetros é: {milímetros:.2f}")