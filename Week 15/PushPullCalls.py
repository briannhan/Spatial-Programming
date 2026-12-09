# Import the module
import PushPullData

# Login and extract file information from ArcGIS Online
PushPullData.loginAndExtract()

# Import modules and set the workspace
import arcpy
import os
from pathlib import Path
cwd = Path(os.getcwd())
arcpy.env.workspace = cwd
arcpy.env.overwriteOutput = True

# Download the desired file
PushPullData.downloadData("Powerplant locations in the continental US", "Shapefile", cwd)

powerplantShapefile = cwd/"Power_Plant_Locations_CONUS"/"Power_Plant_Locations_CONUS.shp"

# Making the folder the shapefile created from my selection
hydropowerDamsFolder = cwd/"HydropowerDamsBefore1950"
if os.path.exists(hydropowerDamsFolder) is False:
    os.mkdir(hydropowerDamsFolder)

# Performing the selection
hydropowerDams = hydropowerDamsFolder/"HydropowerDamsBefore1950.shp"
if os.path.exists(hydropowerDams) is False:
    arcpy.analysis.Select(powerplantShapefile, hydropowerDams, "primary_fu = 'Hydro' AND commission < 1950")


# Upload the edited file
PushPullData.uploadData("HydropowerDamsBefore1950", "Shapefile", "Hydropower Dams Before 1950", "These are hydropower dams commissioned before 1950 in the continental US", ["hydropower", "hydropower dams", "renewable", "renewable energy"])
