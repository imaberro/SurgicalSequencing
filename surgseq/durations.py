"""Surgical duration model (paper Section 4.2). Interface only.

Realised durations are drawn by ICD-10 code from distributions fitted to the hospital's
records (room occupancy, with a 15-minute floor); the expected duration of a case is the
mean of its code. The fitted parameters are derived from clinical records and are not
included.
"""
from ._reserved import reserved


class DurationModel:
    def sample(self, icd10_code, rng) -> float:
        """Realised duration (minutes) of an elective case."""
        return reserved()

    def mean(self, icd10_code) -> float:
        """Expected duration (minutes): the information available before surgery."""
        return reserved()

    def sample_emergency(self, rng) -> float:
        """Duration (minutes) of an emergency case."""
        return reserved()


def fit_duration_model(records, **kwargs) -> DurationModel:
    return reserved()
