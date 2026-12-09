######################################################
# RESPONSE TO QUESTION 2

# Import needed modules and set the workspace
import arcpy
from arcpy.sa import Reclassify, RemapValue
arcpy.env.workspace = r"C:\Users\User\Documents\Teaching\GIS 4653-5653 Spatial Programming and GIS\Labs\Week 11"
arcpy.env.overwriteOutput = True

# Select Philadelphia County and save as a new feature class
paCounties = "Pennsylvania_Counties/PaCounty2025_07"
selectedCounty = "Pennsylvania_Counties/Philly_County"
whereClause = "COUNTY_NAM = 'PHILADELPHIA'"
arcpy.analysis.Select(paCounties,selectedCounty,whereClause)

# Clip the land cover raster to the shape of Philadelphia County
landCover = "PA_Land_Cover/PA_Land_Cover.tif"
newRaster = "PA_Land_Cover/Philly_Land_Cover.tif"
arcpy.management.Clip(in_raster = landCover,
                      out_raster = newRaster,
                      in_template_dataset = selectedCounty,
                      clipping_geometry = "ClippingGeometry",
                      maintain_clipping_extent = "MAINTAIN_EXTENT")

# Reclassify the raster into categories
myRemap = RemapValue([[38,1],[64,1],[103,1],[133,1],[134,1],[231,1],[232,1],[236,1], # Woodland
                      [403,2],[450,2], # Shrubland
                      [552,3],[553,3],[556,3],[557,3],[558,3],[561,3],[563,3], # Vegetation
                      [567,4],[568,4],[574,4],[575,4],[580,4],[581,4],[582,4],[583,4],[584,4], # Urban
                      [579,5]]) # Water
reclass = Reclassify(newRaster,"Value",myRemap,"NODATA")
reclass.save("Philly_Reclass.tif")

######################################################
# RESPONSE TO QUESTION 3

# Convert the reclassified raster into a feature class
polyName = "Philly_Polygon.shp"
newPoly = arcpy.conversion.RasterToPolygon(reclass, polyName, "SIMPLIFY", "Value")

# Add a field for the land cover type names
arcpy.management.AddField(newPoly, "LandType", "TEXT")
# Populate this new field with an Update Cursor
with arcpy.da.UpdateCursor(newPoly,["gridcode", "LandType"]) as cursor:
    for row in cursor:
        # Fill the LandType field with values based on the gridcode field
        if row[0] == 1:
            row[1] = "Woodland"
            cursor.updateRow(row)
        elif row[0] == 2:
            row[1] = "Shrubland"
            cursor.updateRow(row)
        elif row[0] == 3:
            row[1] = "Vegetation"
            cursor.updateRow(row)
        elif row[0] == 4:
            row[1] = "Urban"
            cursor.updateRow(row)
        else:
            row[1] = "Water"
            cursor.updateRow(row)
            
######################################################
# RESPONSE TO QUESTION 4

# Dissolve the attribute table to five rows only
dissolved = "Philly_Dissolve.shp"
arcpy.management.Dissolve(newPoly,dissolved,"LandType")

# Create a search cursor that reads through the ShapeArea column
cursor = arcpy.da.SearchCursor(dissolved,["LandType","SHAPE@AREA"])

# Variables to fill by iterating using the cursor object
totalArea = 0
individualArea = []
landTypes = []

# Perform the iteration 
for row in cursor:
    totalArea = totalArea + row[1]
    individualArea.append(row[1])
    landTypes.append(row[0])

# Formatted sentence to complete
sentence = "The percentage of Philadelphia County that is {0} is {1}"

# Iterate through the filled list to create this sentence five times
for i in range(len(individualArea)):
    percentArea = individualArea[i]/totalArea*100
    print(sentence.format(landTypes[i],round(percentArea,2)),"%")

# Delete the cursor object
del cursor