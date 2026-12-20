"""
1D Convolutional Network (Tabular1DCNNModel) for Heterogeneous Telemetry IDS.

Designed for TON_IoT network flows (~80 mixed numeric + one-hot Zeek features,
10 classes). Replaces BatchNorm with GroupNorm so client feature extractors
aggregate safely under Non-IID Federated Learning.
"""

from typing import Any, Tuple

try:
    import torch
    import torch.nn as nn
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False
    nn = object
    torch = None

from src.base.model import BaseFederatedModel


if HAS_TORCH:
    class Tabular1DCNNModel(BaseFederatedModel):
        """
        Lightweight 1D-CNN for tabular network telemetry (TON_IoT).

        Architecture:
            (B, D) -> reshape (B, 1, D)
            -> Conv1d(1, 32, k=3, pad=1) -> GroupNorm(4, 32) -> GELU -> Dropout
            -> Conv1d(32, 64, k=3, pad=1) -> GroupNorm(8, 64) -> GELU -> AdaptiveAvgPool1d(4)
            -> Flatten -> Linear(256, head_dim) -> GELU -> Dropout -> Linear(head_dim, num_classes)
        """

        def __init__(
            self,
            input_dim: int = 80,
            hidden_dims: Tuple[int, ...] = (64,),
            num_classes: int = 10,
            dropout_rate: float = 0.2,
            channels: Tuple[int, int] = (32, 64),
        ):
            super().__init__()
            self.input_dim = int(input_dim)
            self.hidden_dims = tuple(hidden_dims)
            self.num_classes = int(num_classes)
            self.dropout_rate = float(dropout_rate)

            c1, c2 = int(channels[0]), int(channels[1])
            head_dim = int(hidden_dims[-1]) if hidden_dims else 64
            drop_layer = nn.Dropout(self.dropout_rate) if self.dropout_rate > 0.0 else nn.Identity()

            self.features = nn.Sequential(
                nn.Conv1d(1, c1, kernel_size=3, padding=1),
                nn.GroupNorm(num_groups=min(4, c1), num_channels=c1),
                nn.GELU(),
                drop_layer,
                nn.Conv1d(c1, c2, kernel_size=3, padding=1),
                nn.GroupNorm(num_groups=min(8, c2), num_channels=c2),
                nn.GELU(),
                nn.AdaptiveAvgPool1d(4),
            )
            self.classifier = nn.Sequential(
                nn.Flatten(),
                nn.Linear(c2 * 4, head_dim),
                nn.GELU(),
                drop_layer,
                nn.Linear(head_dim, self.num_classes),
            )
            self._init_weights()

        def _init_weights(self) -> None:
            for m in self.modules():
                if isinstance(m, (nn.Conv1d, nn.Linear)):
                    nn.init.kaiming_normal_(m.weight, mode="fan_in", nonlinearity="relu")
                    if m.bias is not None:
                        nn.init.zeros_(m.bias)

        def forward(self, x: torch.Tensor, **kwargs: Any) -> torch.Tensor:
            if x.ndim == 2:
                x = x.unsqueeze(1)
            feats = self.features(x)
            return self.classifier(feats)

else:
    class Tabular1DCNNModel:  # type: ignore[no-redef]
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            raise ImportError("PyTorch is required for Tabular1DCNNModel. Please install torch.")
