from global_utils import separator
from neuron_class import SimpleNeuron, BiasedNeuron

def show_simple_neuron_example() -> None:
    print("\n" + separator)
    print("EJEMPLO 1: SimpleNeuron (sin bias)")
    print(separator)

    neurona = SimpleNeuron(weights=[0.5, -1.0, 2.0])
    print(f"Pesos iniciales: {neurona.weights}")

    inputs1 = [1.0, 2.0, 3.0]
    dot_result1 = neurona.dot(inputs1)
    prediction1 = neurona.predict(inputs1)

    print(f"\n Inputs: {inputs1}")
    print(f"   Cálculo: (1.0 × 0.5) + (2.0 × -1.0) + (3.0 × 2.0)")
    print(f"   Dot product: {dot_result1}")
    print(f"   ReLU({dot_result1}) = {prediction1}")

    inputs2 = [-1.0, 1.0, 0.5]
    dot_result2 = neurona.dot(inputs2)
    prediction2 = neurona.predict(inputs2)

    print(f"\n Inputs: {inputs2}")
    print(f"   Cálculo: (-1.0 × 0.5) + (1.0 × -1.0) + (0.5 × 2.0)")
    print(f"   Dot product: {dot_result2}")
    print(f"   ReLU({dot_result2}) = {prediction2}")

    print(f"\nActualizando pesos...")
    neurona.set_weights([1.0, 1.0, 1.0])
    print(f"Nuevos pesos: {neurona.weights}")

    dot_result3 = neurona.dot(inputs1)
    prediction3 = neurona.predict(inputs1)
    print(f"\n Inputs: {inputs1}")
    print(f"   Dot product: {dot_result3}")
    print(f"   ReLU({dot_result3}) = {prediction3}")


def show_biased_neuron_example() -> None:
    print("\n" + separator)
    print("EJEMPLO 2: BiasedNeuron (con bias)")
    print(separator)

    neurona_bias = BiasedNeuron(weights=[0.5, -1.0, 2.0], bias=-3)
    print(f"Pesos: {neurona_bias.weights}")
    print(f"Bias: {neurona_bias.bias}")

    inputs1 = [1.0, 2.0, 3.0]
    dot_result1 = neurona_bias.dot(inputs1)
    prediction1 = neurona_bias.predict(inputs1)

    print(f"\n Inputs: {inputs1}")
    print(f"   Cálculo: (1.0 × 0.5) + (2.0 × -1.0) + (3.0 × 2.0) + bias({neurona_bias.bias})")
    print(f"   Dot product con bias: {dot_result1}")
    print(f"   ReLU({dot_result1}) = {prediction1}")

    inputs2 = [0.0, 0.0, 1.0]
    dot_result2 = neurona_bias.dot(inputs2)
    prediction2 = neurona_bias.predict(inputs2)

    print(f"\n Inputs: {inputs2}")
    print(f"   Cálculo: (0.0 × 0.5) + (0.0 × -1.0) + (1.0 × 2.0) + bias({neurona_bias.bias})")
    print(f"   Dot product con bias: {dot_result2}")
    print(f"   ReLU({dot_result2}) = {prediction2}")

    print(f"\nProbando con bias positivo...")
    neurona_bias2 = BiasedNeuron(weights=[0.5, -1.0, 2.0], bias=5)
    print(f"Nuevo bias: {neurona_bias2.bias}")

    dot_result3 = neurona_bias2.dot(inputs2)
    prediction3 = neurona_bias2.predict(inputs2)

    print(f"\nputs: {inputs2}")
    print(f"   Dot product con bias: {dot_result3}")
    print(f"   ReLU({dot_result3}) = {prediction3}")