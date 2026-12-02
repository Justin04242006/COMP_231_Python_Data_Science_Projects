#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 29 13:30:49 2026

@author: justinpeabody
"""

#This repository contains the code used to analyze datasets using various Python packages. It contains three projects:
    
#The first project, Small_project_1_Numpy, uses Numpy Ufuncs to calculate summary statistics of historical 2024 weather data from Tromso, Norway and then write these statistics to a csv file in a format designated by my professor.
#This project is interested in four specific fields in the Tromso dataset: total precipitation (mm), snow depth (mm), maximum temperature (degrees C) and minimum temperature (degrees C). Every row corresponds to a day in 2024. 
#This project required me to use these four fields and only Numpy Ufuncs to answer the following questions:
    
#1.	How many days out of the year is there precipitation?
#2.	What is the average and standard deviation of precipitation (in inches [not mm]) in 2024?
#3.	How many days was their snow on the ground per month?
#4.	What was the maximum snow on the ground per month?
#5.	What is the minimum and maximum recorded temperature per month?
#6.	Assuming that precipitation fallen when the temperature is below 0 degrees C is snow, how many days did it snow during 2024? Rain during 2024? Neither?
#7.	Which month experienced the least number of days of snow or rain?


#The second project, Small_project_2_Pandas, uses Numpy and Pandas modules to perform various data analysis and aggregation tasks on a Kaggle dataset of 1980s songs. 
# Link to the Kaggle dataset: https://www.kaggle.com/datasets/thebumpkin/1980s-classic-hits-with-spotify-data?resource=download

#This project required me to use all the columns in the dataset (see above link for column descriptions), NumPy Ufuncs, and Pandas modules to answer each of the following questions by creaitng a formatted Pandas dataframe storing the results of my analysis for that question.

#1) How does the happiness level of songs change throughout the decade)?
#2) How does the duration of a song relate to its danceability?
#3) Are higher-tempo songs more popular?
#4) Which artists have the highest proportion of danceable songs?


#The third project, Small_Project_3_Matplotlib, uses Numpy and Pandas to clean a dataset of avocado sales across several US cities from 2015 to 2017 and then uses Matplotlib to generate 4 plots from the cleaned dataset, including the following:
    
#1) a visualization of the trends in the sales of "conventional" and "organic" avocados to allow viewers to distinguish the sales trends of each avocado type
#2) A visualization of the cities that bought the most avocados for the three year period, including both the total amopunt of avocados sold and the annual breakdown of sales between the top selling cities
#3) A visualization of monthly fluctuations in avocado sales price for Chicago, Los Angeles, Miami/Ft. Lauderdale, and Boston
#4) A visualization of the preference for "conventional" versus "organic" avocados among the five cities with the highest total avocado sales, displaying the proportion of sales for each type of avocado in these five cities over the years

#The avocado dataset contains five variables: the date, the average price of avocados on that day, the number of avocados sold, the type of avocado sold (conventional or organic), and the city where the sales took place.



    