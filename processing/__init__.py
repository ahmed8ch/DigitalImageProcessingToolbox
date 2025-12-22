"""Processing Package - Image processing functions organized by category."""

# Basic
from .basic import convert, info

# Transform
from .transform import geometric

# Enhance
from .enhance import histogram, intensity, filters

# Analyze
from .analyze import edges, segment, morphology

# Frequency
from .frequency import fourier

# Advanced (Optional)
from .advanced import compression
