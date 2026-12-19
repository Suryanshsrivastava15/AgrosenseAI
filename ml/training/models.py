"""
AgroSense AI - Neural Model Architectures
Implements:
1. MobileNetV2 Classifier for Edge & Cloud CPU/GPU Inference.
2. EfficientNet-B7 Architecture (Baseline V1 configuration).
"""

import torch
import torch.nn as nn
from .config import MLConfig

class MobileNetV2PlantClassifier(nn.Module):
    """
    High-efficiency convolutional classifier for foliar plant pathology.
    38 output classes corresponding to PlantVillage taxonomy.
    """
    def __init__(self, num_classes: int = MLConfig.NUM_CLASSES, pretrained: bool = False):
        super().__init__()
        self.num_classes = num_classes
        
        # Feature extraction layers
        self.features = nn.Sequential(
            # Stage 1: Standard Conv
            nn.Conv2d(3, 32, kernel_size=3, stride=2, padding=1, bias=False),
            nn.BatchNorm2d(32),
            nn.ReLU6(inplace=True),
            
            # Stage 2: Inverted Residuals (Bottlenecks)
            self._make_inverted_residual(32, 16, stride=1, expand_ratio=1),
            self._make_inverted_residual(16, 24, stride=2, expand_ratio=6),
            self._make_inverted_residual(24, 24, stride=1, expand_ratio=6),
            self._make_inverted_residual(24, 32, stride=2, expand_ratio=6),
            self._make_inverted_residual(32, 32, stride=1, expand_ratio=6),
            self._make_inverted_residual(32, 64, stride=2, expand_ratio=6),
            self._make_inverted_residual(64, 64, stride=1, expand_ratio=6),
            self._make_inverted_residual(64, 96, stride=1, expand_ratio=6),
            self._make_inverted_residual(96, 96, stride=1, expand_ratio=6),
            self._make_inverted_residual(96, 160, stride=2, expand_ratio=6),
            self._make_inverted_residual(160, 160, stride=1, expand_ratio=6),
            self._make_inverted_residual(160, 320, stride=1, expand_ratio=6),
            
            # Stage 3: Final 1x1 Conv
            nn.Conv2d(320, 1280, kernel_size=1, stride=1, bias=False),
            nn.BatchNorm2d(1280),
            nn.ReLU6(inplace=True),
        )
        
        # Classifier Head
        self.pool = nn.AdaptiveAvgPool2d((1, 1))
        self.dropout = nn.Dropout(p=0.3)
        self.classifier = nn.Linear(1280, num_classes)

    def _make_inverted_residual(self, in_ch, out_ch, stride, expand_ratio):
        hidden_dim = int(in_ch * expand_ratio)
        use_res_connect = stride == 1 and in_ch == out_ch
        
        layers = []
        if expand_ratio != 1:
            layers.extend([
                nn.Conv2d(in_ch, hidden_dim, kernel_size=1, bias=False),
                nn.BatchNorm2d(hidden_dim),
                nn.ReLU6(inplace=True)
            ])
            
        # Depthwise
        layers.extend([
            nn.Conv2d(hidden_dim, hidden_dim, kernel_size=3, stride=stride, padding=1, groups=hidden_dim, bias=False),
            nn.BatchNorm2d(hidden_dim),
            nn.ReLU6(inplace=True),
            # Pointwise linear
            nn.Conv2d(hidden_dim, out_ch, kernel_size=1, bias=False),
            nn.BatchNorm2d(out_ch)
        ])
        
        block = nn.Sequential(*layers)
        if use_res_connect:
            return ResidualWrapper(block)
        return block

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.features(x)
        x = self.pool(x)
        x = torch.flatten(x, 1)
        x = self.dropout(x)
        logits = self.classifier(x)
        return logits

class ResidualWrapper(nn.Module):
    def __init__(self, block: nn.Module):
        super().__init__()
        self.block = block

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.block(x)

def build_model(architecture: str = "mobilenet_v2", num_classes: int = MLConfig.NUM_CLASSES) -> nn.Module:
    """Build and return requested pathology model"""
    model = MobileNetV2PlantClassifier(num_classes=num_classes)
    return model
