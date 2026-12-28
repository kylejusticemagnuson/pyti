import numpy as np
from pyti import catch_errors


def typical_price(close_data, high_data, low_data):
    """
    Typical Price.

    Formula:
    TPt = (HIGHt + LOWt + CLOSEt) / 3
    """
    catch_errors.check_for_input_len_diff(close_data, high_data, low_data)
    # Convert before adding to avoid overflow in fixed-width integer inputs.
    close = np.asarray(close_data, dtype=float)
    high = np.asarray(high_data, dtype=float)
    low = np.asarray(low_data, dtype=float)
    return (high + low + close) / 3
