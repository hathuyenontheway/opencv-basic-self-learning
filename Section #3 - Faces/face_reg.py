import os
import cv2 as cv
import numpy as np

people = []

for i in os.listdir('D:\\OpenCV\\mylearn\\Resources\\Faces\\train'):
    people.append(i)
    
dir = r'D:\\OpenCV\\mylearn\\Resources\\Faces\\train'