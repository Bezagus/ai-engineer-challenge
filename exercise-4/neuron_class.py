from typing import List

class SimpleNeuron:
    def __init__(self, weights: List[float]) -> None:
        self.weights: List[float] = weights

    def set_weights(self, weights: List[float]) -> None:
        self.weights = weights

    def dot(self, inputs: List[float]) -> float:
        if len(inputs) != len(self.weights):
            raise ValueError(
                f"Las dimensiones no coinciden: inputs={len(inputs)}, "
                f"weights={len(self.weights)}"
            )

        result = sum(inp * weight for inp, weight in zip(inputs, self.weights))
        return result

    def predict(self, inputs: List[float]) -> float:
        dot_result = self.dot(inputs)
        relu_result = dot_result if dot_result > 0 else 0
        return relu_result


class BiasedNeuron(SimpleNeuron):
    def __init__(self, weights: List[float], bias: int) -> None:
        super().__init__(weights)
        self.bias: int = bias

    def dot(self, inputs: List[float]) -> float:
        dot_result = super().dot(inputs)
        return dot_result + self.bias