from pizza_padrao import PizzaPadrao

def main():
    # Criamos os objetos
    pizza_calabresa = PizzaPadrao("Calabresa", "Pequeno", 50, "Tomate, Oregano, Calabresa")
    pizza_marguerita = PizzaPadrao("Marguerita", "Médio", 80, "Tomate, oregano, manjericao, mussarela")

    pizza_calabresa.mostrar_detalhes()
    pizza_marguerita.mostrar_detalhes()

if __name__ == "__main__":
    main()


