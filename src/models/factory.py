"""
Model factory resolving PyTorch backbones from configuration or identifiers.
"""

from typing import Any, Tuple


MODEL_ALIASES = {
    "tabular_mlp": "tabular_mlp",
    "mlp": "tabular_mlp",
    "tabulariotmlp": "tabular_mlp",
    "tabular_resnet": "tabular_resnet",
    "resnet": "tabular_resnet",
    "tabular_cnn1d": "tabular_cnn1d",
    "cnn1d": "tabular_cnn1d",
    "1dcnn": "tabular_cnn1d",
}


def build_model(
    model_type: str = "tabular_mlp",
    input_dim: int = 39,
    hidden_dims: Tuple[int, ...] = (128, 64),
    num_classes: int = 8,
    dropout_rate: float = 0.2,
    **extra_kwargs: Any,
) -> Any:
    """Instantiates a federated tabular IDS model architecture."""
    key = MODEL_ALIASES.get(str(model_type).lower().strip())
    if key is None:
        raise ValueError(
            f"Unsupported model_type: '{model_type}'. Choose from 'tabular_mlp', 'tabular_resnet', 'tabular_cnn1d'."
        )

    if key == "tabular_mlp":
        from .tabular_mlp import TabularIoTMLPModel
        return TabularIoTMLPModel(
            input_dim=int(input_dim),
            hidden_dims=tuple(hidden_dims),
            num_classes=int(num_classes),
            dropout_rate=float(dropout_rate),
        )
    if key == "tabular_resnet":
        from .tabular_resnet import TabularResNetModel
        return TabularResNetModel(
            input_dim=int(input_dim),
            hidden_dims=tuple(hidden_dims),
            num_classes=int(num_classes),
            dropout_rate=float(dropout_rate),
        )
    from .tabular_cnn1d import Tabular1DCNNModel
    return Tabular1DCNNModel(
        input_dim=int(input_dim),
        hidden_dims=tuple(hidden_dims),
        num_classes=int(num_classes),
        dropout_rate=float(dropout_rate),
    )
