"""
Tabular Residual Network (TabularResNetModel) for Multi-Protocol IIoT Intrusion Detection.

Designed for Edge-IIoTset (15 attack classes, ~56 heterogeneous protocol features).
Uses LayerNorm instead of BatchNorm so client statistics remain immune to Non-IID skew
during Federated Learning weight aggregation.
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
    class _TabularResBlock(nn.Module):
        """Pre/post-normalized residual MLP block without BatchNorm."""

        def __init__(self, hidden_dim: int, dropout_rate: float = 0.2):
            super().__init__()
            self.fc1 = nn.Linear(hidden_dim, hidden_dim)
            self.norm1 = nn.LayerNorm(hidden_dim)
            self.act = nn.GELU()
            self.drop = nn.Dropout(dropout_rate) if dropout_rate > 0.0 else nn.Identity()
            self.fc2 = nn.Linear(hidden_dim, hidden_dim)

        def forward(self, x: torch.Tensor) -> torch.Tensor:
            h = self.drop(self.act(self.norm1(self.fc1(x))))
            h = self.drop(self.fc2(h))
            return x + h


    class TabularResNetModel(BaseFederatedModel):
        """
        Lightweight Residual Network tailored to multi-protocol Edge-IIoTset flows.

        Architecture:
            Linear(input_dim, hidden_dim) -> LayerNorm -> GELU
            -> num_blocks x _TabularResBlock(hidden_dim)
            -> LayerNorm -> Linear(hidden_dim, num_classes)
        """

        def __init__(
            self,
            input_dim: int = 56,
            hidden_dims: Tuple[int, ...] = (128, 128),
            num_classes: int = 15,
            dropout_rate: float = 0.2,
            num_blocks: int | None = None,
        ):
            super().__init__()
            hidden_dim = int(hidden_dims[0]) if hidden_dims else 128
            resolved_blocks = int(num_blocks) if num_blocks is not None else max(1, len(hidden_dims))

            self.input_dim = int(input_dim)
            self.hidden_dims = tuple(hidden_dims)
            self.num_classes = int(num_classes)
            self.dropout_rate = float(dropout_rate)

            self.stem = nn.Sequential(
                nn.Linear(self.input_dim, hidden_dim),
                nn.LayerNorm(hidden_dim),
                nn.GELU(),
            )
            self.blocks = nn.Sequential(
                *[_TabularResBlock(hidden_dim, dropout_rate=self.dropout_rate) for _ in range(resolved_blocks)]
            )
            self.head = nn.Sequential(
                nn.LayerNorm(hidden_dim),
                nn.Linear(hidden_dim, self.num_classes),
            )
            self._init_weights()

        def _init_weights(self) -> None:
            for m in self.modules():
                if isinstance(m, nn.Linear):
                    nn.init.kaiming_normal_(m.weight, mode="fan_in", nonlinearity="relu")
                    if m.bias is not None:
                        nn.init.zeros_(m.bias)

        def forward(self, x: torch.Tensor, **kwargs: Any) -> torch.Tensor:
            h = self.stem(x)
            h = self.blocks(h)
            return self.head(h)

else:
    class TabularResNetModel:  # type: ignore[no-redef]
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            raise ImportError("PyTorch is required for TabularResNetModel. Please install torch.")
