import numpy as np
from pyti import catch_errors
from pyti.function_helper import fill_for_noncomputable_vals


def _periods_since_extreme(window, extreme):
    value = extreme(window)
    if value != value:  # NaN is not equal to itself.
        return np.nan
    return list(reversed(window)).index(value)


def aroon_up(data, period):
    """
    Aroon Up. Windows containing a missing price produce NaN.

    Formula:
    AROONUP = (((PERIOD) - (PERIODS since PERIOD high)) / (PERIOD)) * 100
    """
    catch_errors.check_for_period_error(data, period)
    period = int(period)

    a_up = [((period -
            _periods_since_extreme(data[idx-period:idx+1], np.max)) /
            float(period)) * 100 for idx in range(period, len(data))]
    a_up = fill_for_noncomputable_vals(data, a_up)
    return a_up


def aroon_down(data, period):
    """
    Aroon Down. Windows containing a missing price produce NaN.

    Formula:
    AROONDWN = (((PERIOD) - (PERIODS SINCE PERIOD LOW)) / (PERIOD)) * 100
    """
    catch_errors.check_for_period_error(data, period)
    period = int(period)

    a_down = [((period -
            _periods_since_extreme(data[idx-period:idx+1], np.min)) /
            float(period)) * 100 for idx in range(period, len(data))]
    a_down = fill_for_noncomputable_vals(data, a_down)
    return a_down
