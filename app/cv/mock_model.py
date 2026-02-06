import numpy as np

ARTIFACT_CLASSES = [
    "pottery", "tools", "bones", "coins", "textiles",
    "metal", "stone", "glass", "organic",
]


class MockInterpreter:
    """Returns deterministic pseudo-random predictions for development."""

    def predict(self, input_data: np.ndarray) -> np.ndarray:
        seed = int(np.abs(np.sum(input_data[:100])) * 1000) % (2**31)
        rng = np.random.RandomState(seed)

        raw = rng.exponential(1.0, size=len(ARTIFACT_CLASSES))
        dominant = rng.randint(0, len(ARTIFACT_CLASSES))
        raw[dominant] *= 3.0
        probabilities = raw / raw.sum()

        return probabilities.astype(np.float32)
