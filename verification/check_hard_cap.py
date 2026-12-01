"""Finite checks for the hard-cap simplex estimator with three labels."""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import asin, isclose, pi, sqrt, tan

import numpy as np


ROUNDS_PER_LEVEL = 4
LABELS = 3
BETA = Fraction(2, 3)
DYADIC_MSE_CONSTANT = Fraction(16, 9) * sum(
    BETA**j for j in range(ROUNDS_PER_LEVEL)
) / (1 - 4 * BETA**ROUNDS_PER_LEVEL) + 4


def clock_schedule(scale):
    top_exponent = scale.bit_length() - 1
    return tuple(
        1 << exponent
        for exponent in range(top_exponent, 1, -1)
        for _ in range(ROUNDS_PER_LEVEL)
    )


def query_count(schedule):
    return 1 + LABELS * sum(2 * size - 1 for size in schedule)


def variance_factor(size):
    return (size - 2) / size * tan(pi / size) ** 2


@lru_cache(maxsize=None)
def sine_clock(size):
    labels = np.arange(1, size)
    alpha = pi / size
    transform = sqrt(2 / size) * np.sin(alpha * np.outer(labels, labels))
    readouts = (1 - np.cos(alpha * labels) / np.cos(alpha)) / 2
    readouts[0] = 0
    readouts[-1] = 1
    return labels, transform, readouts


def clock_law(size, probability):
    labels, transform, readouts = sine_clock(size)
    small_probability = min(probability, 1 - probability)
    phase = 2 * asin(sqrt(small_probability))
    # The unphased clock transforms exactly to the first basis vector.
    # Isolating it keeps the check informative at small probabilities.
    amplitude = transform @ (transform[0] * np.expm1(1j * phase * labels))
    amplitude[0] += 1
    weights = np.abs(amplitude) ** 2
    if probability > 0.5:
        weights = weights[::-1]
    return readouts, weights


def numeric_covariance(probabilities, scale):
    schedule = clock_schedule(scale)
    diagonal = probabilities * (1 - probabilities)
    cov = np.diag(probabilities) - np.outer(probabilities, probabilities)
    # The diagonal expression avoids cancellation in the nearly deterministic case.
    np.fill_diagonal(cov, diagonal)
    transform = np.eye(LABELS) - probabilities[:, None]
    for size in reversed(schedule):
        kappa = variance_factor(size)
        assert kappa <= 16 / size**2
        variances = []
        for p in probabilities:
            readouts, weights = clock_law(size, p)
            measured_mean = np.dot(weights, readouts)
            measured_variance = np.dot(weights, (readouts - p) ** 2)
            assert isclose(np.sum(weights), 1, rel_tol=2e-12)
            assert isclose(measured_mean, p, rel_tol=2e-11, abs_tol=0)
            assert isclose(measured_variance, kappa * p * (1 - p), rel_tol=2e-10)
            variances.append(measured_variance)
        var = np.diag(variances)
        residual_second_moment = float(BETA) ** 2 + sum(variances) / LABELS**2
        assert residual_second_moment <= float(BETA)
        cov = transform @ var @ transform.T / LABELS**2 + residual_second_moment * cov
    return cov


def fraction_clock_law(probability):
    return (
        (Fraction(0), (1 - probability) ** 2),
        (Fraction(1, 2), 2 * probability * (1 - probability)),
        (Fraction(1), probability**2),
    )


def exact_covariance(probabilities, rounds):
    indices = range(LABELS)
    coordinate_variances = [p * (1 - p) / 2 for p in probabilities]
    instantaneous_cov = tuple(
        tuple(
            sum(
                (int(i == k) - probabilities[i])
                * (int(j == k) - probabilities[j])
                * coordinate_variances[k]
                for k in indices
            ) / LABELS**2
            for j in indices
        )
        for i in indices
    )
    residual_second_moment = BETA**2 + sum(coordinate_variances) / LABELS**2
    covariance = tuple(
        tuple(int(i == j) * probabilities[i] - probabilities[i] * probabilities[j] for j in indices)
        for i in indices
    )
    for _ in range(rounds):
        covariance = tuple(
            tuple(instantaneous_cov[i][j] + residual_second_moment * covariance[i][j] for j in indices)
            for i in indices
        )
    return covariance


def check_exact_law(probabilities, rounds):
    indices = range(LABELS)
    atoms = []
    for choices in product(*(fraction_clock_law(p) for p in probabilities)):
        values, weights = zip(*choices)
        a, b, c = weights
        if a * b * c:
            atoms.append((tuple(value / LABELS for value in values), a * b * c))
    mass = Fraction(0)
    mean = [Fraction(0) for _ in indices]
    full_cov = [[Fraction(0) for _ in indices] for _ in indices]
    for tail in indices:
        if not probabilities[tail]:
            continue
        for record in product(atoms, repeat=rounds):
            point = tuple(Fraction(int(i == tail)) for i in indices)
            weight = probabilities[tail]
            for allocation, stage_weight in reversed(record):
                residual = 1 - sum(allocation)
                point = tuple(allocation[i] + residual * point[i] for i in indices)
                weight *= stage_weight
            assert min(point) >= 0 and sum(point) == 1
            mass += weight
            errors = [point[i] - probabilities[i] for i in indices]
            for i in indices:
                mean[i] += weight * point[i]
                for j in indices:
                    full_cov[i][j] += weight * errors[i] * errors[j]
    assert mass == 1
    assert tuple(mean) == probabilities
    assert tuple(map(tuple, full_cov)) == exact_covariance(probabilities, rounds)


def main():
    exact_cases = (
        (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)),
        (Fraction(127, 128), Fraction(3, 512), Fraction(1, 512)),
        (Fraction(0), Fraction(1, 3), Fraction(2, 3)),
        (Fraction(1), Fraction(0), Fraction(0)),
    )
    for probabilities, rounds in product(exact_cases, (1, 2)):
        check_exact_law(probabilities, rounds)
    print(f"Exact rational enumeration passed for {2 * len(exact_cases)} small-stage laws.")

    scales = (1, 3, 4, 7, 8, 16, 31, 32, 64, 128)
    rare_masses = (0, 1e-14, 1e-10, 1e-6, 0.01, 0.25, 0.5, 1)
    splits = (0, 0.01, 0.25, 0.5, 0.99, 1)
    max_ratio = 0
    for s, q, scale in product(rare_masses, splits, scales):
        probabilities = np.array([1 - s, s * q, s * (1 - q)])
        coordinate_risks = np.diag(numeric_covariance(probabilities, scale))
        variances = probabilities * (1 - probabilities)
        # Use the upper bound in terms of the requested scale, after dyadic rounding.
        assert np.all(coordinate_risks * scale**2 <= 4 * float(DYADIC_MSE_CONSTANT) * variances)
        if s > 0:
            max_ratio = max(max_ratio, sum(coordinate_risks) * scale**2 / s)
    print(f"DST-based variance recursion passed for {len(scales) * len(rare_masses) * len(splits)} cases.")
    print(f"Largest observed MSE * T^2 / s on the nonzero rare grid: {max_ratio:.6g}.")

    for scale in range(1, 4097):
        schedule = clock_schedule(scale)
        count = query_count(schedule)
        assert count < 48 * scale
        if scale < 4:
            assert not schedule and count == 1
        else:
            size = schedule[0]
            levels = size.bit_length() - 2
            assert count == 1 + 12 * (4 * size - 8 - levels)
    print("Exact query formula and Q < 48T passed for all integer T from 1 through 4096.")


if __name__ == "__main__":
    main()
