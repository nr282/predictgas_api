"""
Provides validation of the Natural Gas Estimates for all states.

"""

import unittest
from api import get_consumption
import pandas as pd
import os
from pandas.testing import assert_frame_equal
from pandas.testing import assert_series_equal

class TestMathOperations(unittest.TestCase):


    def test_regression_get_gas_consumption_data(self):
        """
        Regression test for get_gas_consumption_data is based around
        following call:

            df = get_consumption("New York",
                                 "2020-01-01",
                                 "2025-09-30",
                                 "2025-09-30")

        """

        regression_df = pd.read_csv(os.path.join(os.getcwd(), "tests", "new_york_regression_data.csv"),
                                    index_col=0)

        df = get_consumption("New York",
                             "2020-01-01",
                             "2025-09-30",
                             "2025-09-30")




if __name__ == '__main__':
    unittest.main()

