# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 10:30:38 2026

@author: brian

This is a module containing functions that are made for question 2. THis module
will be called in another script.
"""
import re
codeList = ["GIS 1313", "GIS 2023", "GIS 3003", "GIS 4013", "GIS 4133",
            "GIS 4243", "GIS 4253", "GIS 4653", "GIS 4923", "GIS 5013",
            "GIS 5133", "GIS 5243", "GIS 5253", "GIS 5653", "GIS 5923"]
allCodes = [re.search(r"[0-9]{4}", code).group(0) for code in codeList]
allCodes = set(allCodes)
nonexistentCourse = "The course does not exist"


def enterCourseCode():
    """
    Asks the user to enter in a 4-digit course code for the class they are
    interested in.

    Returns
    -------
    The class the student is interested in
    """
    courseCode = input("Please enter in the 4-digit code of the class you're interested in: ")
    if courseCode.isnumeric() is False:
        print("The code you entered in contains characters other than digits. Please enter in digits only")
        return
    elif len(courseCode) != 4:
        print("The code you entered in does not contain exactly 4 digits. Please enter in exactly 4 digits")
        return
    else:
        if courseCode in allCodes:
            return courseCode
        else:
            return nonexistentCourse


def timeOfDay():
    """
    Takes a user input that is the 4-digit code of a class the user is
    interested in and then returns the time of day of the class.

    Returns
    -------
    A string describing the time of day of the class.
    """
    courseCode = enterCourseCode()
    morningClasses = ["1313", "2023", "3003", "4133", "4653", "4923", "5653",
                      "5923"]
    if courseCode == nonexistentCourse:
        return nonexistentCourse
    elif courseCode in morningClasses:
        return "The class GIS {0} is in the morning".format(courseCode)
    elif courseCode in allCodes:
        return "The class GIS {0} is in the afternoon".format(courseCode)


def undergradVsGrad():
    """
    Takes a user input that is the 4-digit code of a class the user is
    interested in and tells you whether the class is an undergrad or graduate
    class.

    Returns
    -------
    A string describing whether the class if for undergrads or grad students.
    """
    courseCode = enterCourseCode()
    match = re.search(r"^5", courseCode)
    if courseCode in allCodes:
        if match:
            return "The class GIS {0} is for graduate students".format(courseCode)
        else:
            return "The class GIS {0} is for undergrads".format(courseCode)
    else:
        return nonexistentCourse
