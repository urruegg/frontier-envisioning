"""The named wiki candidate retains every inherited raster refusal (#108)."""
from tests.unit import test_demo_raster_1120 as fixtures


class Wiki1122Raster(fixtures.UserExperience1120Raster):
    version = "1.12.2"
    profile_field = "WIKI_INPUT_PROFILE"
