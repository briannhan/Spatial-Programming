# Import needed modules
from arcgis.gis import GIS
from pathlib import Path
from zipfile import ZipFile
from arcgis.gis import ItemProperties, ItemTypeEnum
import shutil
import os

# This function logs in to ArcGIS Online and extracts high-level information
# about all datasets in a repository
def loginAndExtract():
    # Two global variables are set
    global gis, itemsList
    # Log in to ArcGIS Online account
    gis = GIS('home')
    print("Logged in as " + str(gis.properties.user.username))
    # Look at files in online folder
    myContent = gis.content.search(query="owner:" + gis.users.me.username)
    print(myContent)
    # Create a dictionary that pulls each file's name, data type, and unique ID
    itemsList = []
    for item in myContent:
        itemsList.append({
            "Item ID": item.id,
            "Title": item.title,
            "Type": item.type})
    # Print the dictionary
    print(itemsList)

# This function downloads the desired data from ArcGIS Online
def downloadData(dataset, dataType, filePath):
    # Another global variable is set
    global dataPath
    # This "for" loop reads each dictionary and finds the unique ID for the 
    # Tornado_Data geodatabase
    for i in range(len(itemsList)):
        if dataset in itemsList[i].values() and dataType in itemsList[i].values():
            dataID = itemsList[i]["Item ID"]
            break
        else:
            continue
    print(dataID)
    # Pull the data associated with this specific ID
    desiredData = gis.content.get(dataID)
    print(desiredData)
    # Set the folder directory to where these data will be downloaded
    dataPath = Path(filePath)
    # Download the data to the directory
    desiredData.download(dataPath)
    # Extract the folder contents
    with ZipFile(str(dataPath) + "/" + desiredData.name, 'r') as zip_ref:
        zip_ref.extractall(dataPath)

# This function uploads the edited data back to ArcGIS Online
def uploadData(zipFilePath, newDataset, dataType, dataTitle, dataDescription, dataTags):
    """
    This function was modified from the original uploadData() function because
    I ran into errors while trying to use the original function.

    Parameters
    ----------
    dataFolder : Path-like object
        The folder containing all the files associated with a specific
        shapefile. In this case, it contains the actual shapefile (.shp) as
        well as other associated files.
    zipFilePath : Path-like object
        The path to the zip file that will be created. The zip file will be
        uploaded onto ArcGIS Online
    newDataset : str
        The name of the shapefile as created from my analysis with arcpy.
    dataType : str
        The type of the file.
    dataTitle : str
        The title of the file on ArcGIS Online.
    dataDescription : str
        A short description of the file on ArcGIS Online.
    dataTags : list of str
        List of tags that the file will have on ArcGIS Online.

    Returns
    -------
    None
    """
    # Compress the folder once you are done with your arcpy analysis
    # shutil.make_archive(str(dataPath) + "/" + newDataset, "zip", str(dataPath), newDataset)
    # associatedFiles = os.listdir(dataFolder)
    # print(associatedFiles)
    # with ZipFile(zipFilePath, "w") as z:
    #     for file in associatedFiles:
    #         z.write(file)
    
    # Obtain access to your ArcGIS Online repository
    folder = gis.content.folders.get()
    # Use the .add() and .result() methods to set the properties of the 
    # uploaded folder and specify its filepath
    dataset = folder.add(item_properties = ItemProperties(
        item_type = dataType,
        title=dataTitle,
        description = dataDescription,
        tags=dataTags),
        # file = str(dataPath) + "/" + newDataset + ".zip"
        file=zipFilePath
        ).result()
    # Publish an online feature layer that allows the folder's contents to be viewed
    dataset.publish()

