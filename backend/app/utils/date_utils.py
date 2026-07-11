"""
Date Utilities
"""

from datetime import datetime


def current_year():

    return datetime.now().year


def years_between(year):

    return current_year() - int(year)