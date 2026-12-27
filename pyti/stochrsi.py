import numpy as np
from pyti.function_helper import fill_for_noncomputable_vals
from pyti.relative_strength_index import relative_strength_index


def stochrsi(data, period):
    """
    StochRSI.

    Formula:
    SRSI = ((RSIt - RSI LOW) / (RSI HIGH - LOW RSI)) * 100

    A fully observed RSI window with no range is undefined and returns NaN,
    as do windows without enough RSI data.
    """
    rsi = relative_strength_index(data, period)[period:]
    values = []
    for idx in range(period - 1, len(rsi)):
        window = rsi[idx + 1 - period:idx + 1]
        low, high = np.min(window), np.max(window)
        if np.isfinite(low) and low == high:
            values.append(np.nan)
        else:
            values.append(100 * (rsi[idx] - low) / (high - low))
    return fill_for_noncomputable_vals(data, values)
