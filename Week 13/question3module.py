# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 11:45:23 2026

@author: brian

This is a module containing functions as specified in question 3 of the lab.
"""
import arcpy
from arcpy.sa import Reclassify, RemapValue
from pathlib import Path
import os


def setWorkspace():
    """
    Sets the arcpy workspace. This function assumes the following folder
    structure
    - current working directory
    -- Week 11 Materials
    This function will set the Week 11 Materials folder as the arcpy workspace

    Returns
    -------
    None
    """
    cwd = Path(os.getcwd())
    arcpy.env.workspace = cwd/"Week 11 Materials"
    arcpy.env.overwriteOutput = True
    return


def analyzeLandCover(selectedFeatures, selectedFeaturesSQL, clippedRaster,
                     reclassifiedRaster):
    """
    Analyzes the land cover data for a specific county in Pennsylvania. Using a
    raster file of land cover data in Pennsylvania and a polygon shapefile of
    Pennsylvania counties, this function isolates the land cover data for a
    specific county of interest in Pennsylvania and reclassifies the land
    cover data.

    Parameters
    ----------
    selectedFeatures : str
        The name of the polygon shapefile containing the county of interest.
        No spaces. No file extensions.
    selectedFeaturesSQL : str
        The SQL query used to create the polygon shapefile of the county of
        interest.
    clippedRaster : str
        The name of the raster file containing the land cover data in the
        county of interest. No spaces. No file extensions.
    reclassifiedRaster : str
        The name of the raster file of land cover data in the county of
        interest after reclassifying the land cover data. No spaces. No file
        extensions.

    Returns
    -------
    None
    """
    setWorkspace()
    PAcountiesFolder = Path(arcpy.env.workspace)/"Pennsylvania_Counties"
    PAcounties = PAcountiesFolder/"PaCounty2025_07.shp"
    
    
