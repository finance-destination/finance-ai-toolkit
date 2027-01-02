"""Small deterministic reference library for standard variance calculations.

Not an ETL tool, financial opinion, or general-purpose analysis engine.
All monetary or other amounts must already share the same unit and basis.
Calendar functions support complete calendar months, including fiscal years
starting on the first day of a month; not 4-4-5, weeks or partial months.
SPDX-License-Identifier: GPL-3.0-only
"""
from decimal import Decimal
from datetime import date
from collections.abc import Mapping


def dec(value):
    """Finite exact decimal from int, decimal string or Decimal (no floats)."""
    if isinstance(value, bool) or not isinstance(value, (int, str, Decimal)):
        raise ValueError("use finite decimal strings, integers or Decimal")
    try:
        result = Decimal(value)
    except ArithmeticError as exc:
        raise ValueError("invalid decimal") from exc
    if not result.is_finite():
        raise ValueError("non-finite decimal")
    return result


def delta(a, b):
    """Return conventional growth only on ordinary non-negative bases."""
    a, b = dec(a), dec(b)
    change = a - b
    if b == 0:
        pct, flag = None, "zero_base"
    elif b < 0:
        pct, flag = None, "negative_base"
    elif a < 0:
        pct, flag = None, "sign_transition"
    else:
        pct, flag = change / b * 100, "ordinary"
    return {"a": a, "b": b, "delta": change, "growth_pct": pct,
            "normalized_pct": change / abs(b) * 100 if b and flag != "ordinary" else None,
            "flag": flag}


def rate_delta(a_pct, b_pct):
    """Inputs are percentage values on 0-100 scale, not decimal ratios."""
    pp = dec(a_pct) - dec(b_pct)
    return {"pp": pp, "bp": pp * 100}


def shift_month(period, offset):
    """Shift YYYY-MM by an integral number of months, returning YYYY-MM."""
    if not isinstance(period, str) or len(period) != 7:
        raise ValueError("expected YYYY-MM")
    value = date.fromisoformat(period + "-01")
    if type(offset) is not int:
        raise ValueError("offset must be int")
    ordinal = value.year * 12 + value.month - 1 + offset
    year, month = divmod(ordinal, 12)
    return date(year, month + 1, 1).isoformat()[:7]


def window(end, kind, fiscal_start_month=1, n=None):
    """Return inclusive month keys ending in the declared last CLOSED month.

    FY requires a fiscal year-end month. TTM is 12 months. ROLL requires n.
    YTD/QTD respect fiscal_start_month. Caller checks actual period closure.
    """
    end = shift_month(end, 0)
    if type(fiscal_start_month) is not int or not 1 <= fiscal_start_month <= 12:
        raise ValueError("invalid fiscal year start")
    fiscal_offset = (int(end[5:7]) - fiscal_start_month) % 12
    if not isinstance(kind, str):
        raise ValueError("window kind must be a string")
    kind = kind.upper()
    if kind in ("MONTH", "MTD"):
        length = 1
    elif kind == "QTD":
        length = fiscal_offset % 3 + 1
    elif kind == "YTD":
        length = fiscal_offset + 1
    elif kind == "FY":
        if fiscal_offset != 11:
            raise ValueError("FY must end on fiscal year-end")
        length = 12
    elif kind in ("TTM", "LTM"):
        length = 12
    elif kind == "ROLL":
        if type(n) is not int or n < 1:
            raise ValueError("ROLL requires positive integer n")
        length = n
    else:
        raise ValueError("unknown complete-month window")
    return [shift_month(end, offset) for offset in range(1 - length, 1)]


def prior_window(periods, months=12):
    """Shift each period key, retaining the length; e.g., PY by 12."""
    _validate_periods(periods)
    if type(months) is not int or months < 1:
        raise ValueError("months must be a positive integer")
    return [shift_month(p, -months) for p in periods]


def _validate_periods(periods):
    if not isinstance(periods, (list, tuple)) or not periods or any(not isinstance(p, str) for p in periods):
        raise ValueError("expected a nonempty sequence of month keys")
    if len(set(periods)) != len(periods):
        raise ValueError("missing or duplicate window keys")
    for p in periods:
        shift_month(p, 0)
    if any(shift_month(a, 1) != b for a, b in zip(periods, periods[1:])):
        raise ValueError("window must be ordered and contiguous")


def _complete(series, periods):
    if not isinstance(series, Mapping):
        raise ValueError("series must be one value per unique YYYY-MM key")
    missing = [p for p in periods if p not in series or series[p] is None]
    if missing:
        raise ValueError("missing periods: " + ", ".join(missing))


def aggregate(series, periods, nature="flow"):
    """Monthly flow sum or exact closing stock; never sum stock snapshots.

    Caller checks uniqueness at source BEFORE constructing the dictionary.
    Stock only requires the last month's value; earlier snapshots are not used.
    """
    _validate_periods(periods)
    if nature == "flow":
        _complete(series, periods)
        return sum((dec(series[p]) for p in periods), Decimal(0))
    if nature == "stock":
        _complete(series, periods[-1:])
        return dec(series[periods[-1]])
    raise ValueError("unsupported nature; use ratio for additive bases")


def ratio(numerators, denominators, periods, multiplier=100):
    """Ratio of additive bases across complete months; zero base returns None.

    Only appropriate if both bases are additive for this KPI.
    """
    n = aggregate(numerators, periods)
    d = aggregate(denominators, periods)
    return n / d * dec(multiplier) if d > 0 else None


def eac(actual, forecast, fy, through):
    """Complete FY estimate, with closed months through cutoff (or None).

    Expects segregated dictionaries; rejects overlap within FY and any
    actual after cutoff or forecast before cutoff in that FY. A full-year
    forecast snapshot must be explicitly filtered by the caller.
    """
    _validate_periods(fy)
    if len(fy) != 12:
        raise ValueError("FY requires 12 consecutive months")
    if through is not None and through not in fy:
        raise ValueError("cutoff outside FY")
    if not isinstance(actual, Mapping) or not isinstance(forecast, Mapping):
        raise ValueError("actual and forecast must be mappings")
    end = fy.index(through) + 1 if through is not None else 0
    closed, remaining = fy[:end], fy[end:]
    if set(actual) & set(remaining) or set(forecast) & set(closed):
        raise ValueError("forecast/actual cutoff overlap")
    return ((aggregate(actual, closed) if closed else Decimal(0)) +
            (aggregate(forecast, remaining) if remaining else Decimal(0)))


def flexible_budget(fixed, variable_rate, q_budget, q_actual, actual_cost):
    fixed, rate, q0, q1, cost = map(dec, (fixed, variable_rate, q_budget, q_actual, actual_cost))
    if min(fixed, rate, q0, q1, cost) < 0:
        raise ValueError("requires non-negative standard cost/activity bases")
    static, flex = fixed + rate * q0, fixed + rate * q1
    activity, residual = flex - static, cost - flex
    return {"static": static, "flexible": flex, "activity": activity,
            "vs_flexible": residual, "delta": cost - static,
            "residual": cost - static - activity - residual}


def cost_bridge(sq, aq, sp, ap):
    sq, aq, sp, ap = map(dec, (sq, aq, sp, ap))
    if min(sq, aq, sp, ap) < 0:
        raise ValueError("requires non-negative quantities and rates")
    consumption, price = (aq - sq) * sp, aq * (ap - sp)
    total = aq * ap - sq * sp
    return {"consumption": consumption, "price": price, "delta": total,
            "residual": total - consumption - price}


def fx_bridge(l0, l1, r0, r1):
    """r is reporting currency per unit local currency."""
    l0, l1, r0, r1 = map(dec, (l0, l1, r0, r1))
    if min(r0, r1) <= 0:
        raise ValueError("FX conversion factors must be positive")
    local, fx = (l1 - l0) * r0, l1 * (r1 - r0)
    total = l1 * r1 - l0 * r0
    return {"local": local, "fx": fx, "delta": total, "residual": total - local - fx}


def pvm(base, observed):
    """Sequential homogeneous-unit PVM for common comparable products only.

    base/observed: mappings sku -> (quantity, net_price), strictly positive
    quantities and non-negative net prices. Caller separates new/ceased
    products and non-comparable units. Decimal residual is reported as-is.
    """
    if not isinstance(base, Mapping) or not isinstance(observed, Mapping):
        raise ValueError("pvm requires SKU mappings")
    if not base or base.keys() != observed.keys():
        raise ValueError("pvm requires identical nonempty comparable SKU sets")
    if any(not isinstance(k, str) or not k or any(not isinstance(v, (list, tuple)) or len(v) != 2 for v in (base[k], observed[k])) for k in base):
        raise ValueError("pvm requires string SKU keys and quantity/price pairs")
    rows = [(dec(base[k][0]), dec(base[k][1]), dec(observed[k][0]),
             dec(observed[k][1])) for k in sorted(base)]
    if any(q0 <= 0 or q1 <= 0 or min(p0, p1) < 0 for q0, p0, q1, p1 in rows):
        raise ValueError("positive quantities and non-negative prices required")
    total_q0 = sum(r[0] for r in rows)
    total_q1 = sum(r[2] for r in rows)
    revenue0 = sum(q0 * p0 for q0, p0, _, _ in rows)
    revenue1 = sum(q1 * p1 for _, _, q1, p1 in rows)
    volume = (total_q1 - total_q0) * (revenue0 / total_q0)
    mix = sum(q1 * p0 for _, p0, q1, _ in rows) - total_q1 * (revenue0 / total_q0)
    price = sum(q1 * (p1 - p0) for _, p0, q1, p1 in rows)
    total = revenue1 - revenue0
    return {"base": revenue0, "observed": revenue1, "volume": volume,
            "mix": mix, "price": price, "delta": total,
            "residual": total - volume - mix - price}
