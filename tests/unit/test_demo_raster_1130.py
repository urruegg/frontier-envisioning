"""Named control-plane/Workspace raster policy retains measured Identity inputs (#110)."""
from tests.unit import test_demo_raster_1120 as fixtures


class ControlPlaneWorkspace1130Raster(fixtures.UserExperience1120Raster):
    version = "1.13.0"
    profile_field = "CONTROL_WORKSPACE_INPUT_PROFILE"
