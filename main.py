import pathlib #treats file paths as objects rather than plain text/ handles files and folders
import json
import os #used to interact wiht operating system example: removing files, looking what files are in a directory and running other programs
import math
import random

import numpy as np #matrix math
import cv2 

def get_average_color(img):
    average_color=np.average(np.average(img,axis=0),axis=0)
    average_color=np.around(average_color,decimals=-1)
    average_color=tuple(int(i) for i in average_color)

    return tuple(int(i) for i in average_color)
imgs_animals=pathlib.Path("animals") # we put our dataset folder animals into pathlib.path(), .path() tells the computer to turn the text animals into a path object (exact location on computer) that we can access like checking if animals folder exists
images=list(imgs_animals.glob("*/*.jpg")) 

def get_closest_color(color,colors):
    cr,cg,cb=color

    min_difference=float("inf")
    closest_color=None
    for c in colors:
        r,g,b=eval(c)#makes c of type str to  tuple
        difference=math.sqrt((r-cr)**2+(g-cg)**2+(b-cb)**2)
        if difference<min_difference:
            min_difference=difference
            closest_color=eval(c)
    return closest_color
data={}

if "cache.json" not in os.listdir():
    for img_path in images:
        img=cv2.imread(str(img_path))
        average_color=get_average_color(img)

        color_key=str(average_color)
        if color_key in data:
            data[color_key].append(str(img_path))
        else:
            data[color_key]=[str(img_path)]

    with open ("cache.json","w") as file:
        json.dump(data, file, indent=2,sort_keys=True )
    print("Caching done")
with open("cache.json","r") as file:
    data=json.load(file)

#LOAD INPUT IMAGE 
   
img=cv2.imread("image.png")

if img is None:
    raise ValueError("Could not load image.png.Check the file path")

img_height, img_width =img.shape[:2]
tile_height,tile_width=10,10 #for each img dataset used it is 50 by 50 pixels

original_img=img.copy()#keep original img for color calculations

output_img=img.copy()#create output img


#create tiles 

tiles=[]
for y in range(0, img_height, tile_height):
    for x in range(0, img_width, tile_width ):
        #make the final tiles fit the image boundaries
        y1=min(y+tile_height,img_height)
        x1=min(x+tile_width,img_width)

        tiles.append((y,y1,x,x1))

#process tiles
cv2.namedWindow("Image",cv2.WINDOW_NORMAL)
cv2.resizeWindow("Image",800,600)

for tile in tiles:
    y0,y1,x0,x1=tile
    
    average_color=get_average_color(original_img[y0:y1,x0:x1])
    
    closest_color=get_closest_color(average_color,data.keys())

    i_path=random.choice(data[str(closest_color)])#from the closest color chosen that has a list of different files with the same color, we randomly choose a file
    i=cv2.imread(i_path)
    i=cv2.resize(i,(x1-x0,y1-y0))
    output_img[y0:y1,x0:x1]=i

    cv2.imshow("Image",output_img)
    cv2.waitKey(1)

#save the final mosaic


cv2.imwrite("output.jpg",output_img)

cv2.waitKey(10000)



