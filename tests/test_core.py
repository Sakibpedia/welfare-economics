"""Tests for Welfare Economics.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from welfare_economics.core import ai_insight, analyze

SAMPLE = {'demand_intercept': 100, 'demand_slope': 2, 'supply_slope': 1, 'tax': 10}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
