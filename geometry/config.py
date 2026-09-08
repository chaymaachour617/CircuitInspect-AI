from dataclasses import dataclass


@dataclass
class GeometryConfig:
    """
    Configuration for geometric alignment.
    """

    max_features: int = 2000

    good_match_ratio: float = 0.75

    ransac_threshold: float = 5.0

    draw_matches: bool = True