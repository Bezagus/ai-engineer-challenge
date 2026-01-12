from global_utils import print_number_exercise, separator
from view_neuron import show_biased_neuron_example, show_simple_neuron_example

def main() -> None:
    print_number_exercise(4)

    print("SIMULACIÓN DE NEURONAS ARTIFICIALES")
    print("Implementación de producto escalar y función de activación ReLU\n")

    show_simple_neuron_example()

    show_biased_neuron_example()

    print("\n" + separator)
    print("RESUMEN DE CONCEPTOS")
    print(separator)
    print("• Dot Product: Suma de productos elemento a elemento")
    print("• ReLU: max(0, x) - Activa solo valores positivos")
    print("• Bias: Término independiente que desplaza la activación")
    print("• Herencia: BiasedNeuron extiende SimpleNeuron")
    print(separator)


if __name__ == "__main__":
    main()
