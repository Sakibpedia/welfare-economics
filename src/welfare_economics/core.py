"""Analytics engine for Welfare Economics.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    intercept = float(data["demand_intercept"])
    demand_slope = float(data["demand_slope"])
    supply_slope = float(data["supply_slope"])
    tax = float(data.get("tax", 0.0))
    equilibrium_q = intercept / (demand_slope + supply_slope)
    price = supply_slope * equilibrium_q
    consumer = 0.5 * (intercept - price) * equilibrium_q
    producer = 0.5 * price * equilibrium_q
    qt = (intercept - tax) / (demand_slope + supply_slope)
    dwl = 0.5 * tax * (equilibrium_q - qt)
    return {"equilibrium_qty": round(equilibrium_q, 3), "equilibrium_price": round(price, 3),
            "consumer_surplus": round(consumer, 3), "producer_surplus": round(producer, 3),
            "deadweight_loss": round(dwl, 3)}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    return (f"AI analyst: the policy creates a deadweight loss of "
            f"{result['deadweight_loss']}.")
