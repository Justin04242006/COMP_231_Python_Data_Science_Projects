#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 16:47:33 2026

@author: justinpeabody
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Reading in the avocados data

Avocados_data=pd.read_csv("/Users/justinpeabody/Desktop/COMP_231/In_class_data_projects/COMP_231_Data_Science_Mini_Projects/avocado.csv")

#Cleaning data to only include observations from 2015, 2016, and 2017 for which the value of Number_Avocados_Sold is nonnegative

Avocados_data['Date']=pd.to_datetime(Avocados_data['Date'])
Avocados_data["Year"]=Avocados_data["Date"].dt.strftime("%Y") #Creating a new column with the date formatted as a year so that we can filter by this column 
Avocados_data_filtered=Avocados_data.loc[(Avocados_data["Year"] >= '2015') & (Avocados_data["Year"] <= '2017')]
Avocados_data_filtered_cleaned=Avocados_data_filtered.loc[Avocados_data_filtered["Number_Avocados_Sold"] >= 0]


#Plot 1: Visualize the sales of “conventional” and “organic” avocados for 2015, 2016, and 2017. Your figure should enable the viewer to be able to see trends in sales of these two types of avocados over this three-year period.

#Chosen visualization: stacked bar graph with the year on the x axis, avocados sold on the y axis, where each bar is stacked by the type of avocado

Plot_1_pivot_table=Avocados_data_filtered_cleaned.pivot_table("Number_Avocados_Sold", index=["Year"], columns=["type"], aggfunc="sum")
ax=Plot_1_pivot_table.plot.bar(rot=0, title= "Avocado Sales by Type, 2015-2017", stacked=True, color=["darkgreen", "limegreen"])
ax.set_xlabel("Year")
ax.set_ylabel("Avocados Sold (hundreds of billions)")
ax.legend(loc="lower left")
plt.show()


#Plot 2: Visualize the cities that bought the most avocados for this three-year period. I’m interested in seeing both the total amount of avocados sold and how that breaks down year by year. Furthermore, I’m most interested in those cities that bought the most. Your figure should enable the viewer to easily see how these top consumers compare to each other as well as if there were any trends in their purchasing avocados each year.

#Chosen visualization: grouped bar graph with the year on the x axis, grouped by the set of regions bying the most avocados, and total avocados sold on the y axis

#Aggregating the data to see which regions bought/sold the most avocados

Avocados_sold_by_region=Avocados_data_filtered_cleaned.groupby("region").agg(Num_Avocados_Sold= ("Number_Avocados_Sold", "sum"))
print(Avocados_sold_by_region["Num_Avocados_Sold"].sort_values(ascending=False))

#Not all of these regions are cities. However, the top 3 actual cities with respect to avoccado sales are Los Angeles, Phoenix/Tuscon, Portland, Dallas/Ft.Worth, and Plains.

Avocados_top_5_cities=Avocados_data_filtered_cleaned.loc[Avocados_data_filtered_cleaned["region"].isin(["LosAngeles", "PhoenixTucson", "Portland", "DallasFtWorth", "Plains"])]
Plot_2_pivot_table=Avocados_top_5_cities.pivot_table("Number_Avocados_Sold", index=["Year"], columns=["region"], aggfunc="sum")

ax=Plot_2_pivot_table.plot.bar(rot=0, title="Avocado Sales by Year and Region, 2015-2017", color=["red", "orange", "green", "blue", "purple"])
ax.set_xlabel("Year")
ax.set_ylabel("Avocados Sold (billions)")
ax.legend(loc="lower left")
plt.show()



#Plot 3: How does the price of avocados fluctuate monthly over this three-year period in Chicago? In Miami/Ft. Lauderdale? In Boston? In Los Angeles? Your figure should enable the viewer to easily see how avocado prices have changed over time as well as to see if these trends differ between these three cities and how they compare for any given month between the three cities.

#Chosen visualization: four line graphs (each oine for a different city) with monthly averages of avocado prices within each city

#Aggregating the filtered and cleaned avocados data to only include data from Chicago, Miami/Ft.Lauderdale, Boston, and Los Angeles

Avocados_Chi_LA_Miami_Boston=Avocados_data_filtered_cleaned.loc[Avocados_data_filtered_cleaned['region'].isin(["LosAngeles", "Chicago", "Boston", "MiamiFtLauderdale"])]
Avocados_Chi_LA_Miami_Boston["Month"]=Avocados_Chi_LA_Miami_Boston['Date'].dt.strftime("%b") #Creating a new column with the month abbreviation as a string so we can aggregate avocado sales by month
Plot_3_data=Avocados_Chi_LA_Miami_Boston.groupby(["region", "Month", "Year"]).agg(Avg_avocado_price=("AveragePrice", "mean")).reset_index().set_index("Month").sort_values("Month")
Avocados_2015=Plot_3_data.loc[Plot_3_data["Year"]=="2015"]
Avocados_2016=Plot_3_data.loc[Plot_3_data["Year"]=="2016"]
Avocados_2017=Plot_3_data.loc[Plot_3_data["Year"]=="2017"]

#Dividing the data by year and city so we can generate individual subplots, each representing one of the years

Boston_data_2015=Avocados_2015.loc[Avocados_2015['region']=='Boston'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b")) #Sorting the month abbreviation strings chronologically based on the months they represent (otherwise, the strings would be sorted alphabetically)
Chicago_data_2015=Avocados_2015.loc[Avocados_2015['region']=='Chicago'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))
LA_data_2015=Avocados_2015.loc[Avocados_2015['region']=='LosAngeles'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))
Miami_data_2015=Avocados_2015.loc[Avocados_2015['region']=='MiamiFtLauderdale'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))

Boston_data_2016=Avocados_2016.loc[Avocados_2016['region']=='Boston'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b")) 
Chicago_data_2016=Avocados_2016.loc[Avocados_2016['region']=='Chicago'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))
LA_data_2016=Avocados_2016.loc[Avocados_2016['region']=='LosAngeles'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))
Miami_data_2016=Avocados_2016.loc[Avocados_2016['region']=='MiamiFtLauderdale'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))

Boston_data_2017=Avocados_2017.loc[Avocados_2017['region']=='Boston'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b")) 
Chicago_data_2017=Avocados_2017.loc[Avocados_2017['region']=='Chicago'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))
LA_data_2017=Avocados_2017.loc[Avocados_2017['region']=='LosAngeles'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))
Miami_data_2017=Avocados_2017.loc[Avocados_2017['region']=='MiamiFtLauderdale'].sort_values("Month", key=lambda col: pd.to_datetime(col, format="%b"))

Plot_3=plt.figure()
ax1=Plot_3.add_subplot(3,1,1) #Creating a group of subplots with 3 rows and 1 column
ax1.plot(Boston_data_2015["Avg_avocado_price"], linestyle="dashdot", color="red", marker='o', label="Boston")
ax1.plot(Chicago_data_2015["Avg_avocado_price"], linestyle="dashdot", color="blue", marker='o', label="Chicago")
ax1.plot(LA_data_2015["Avg_avocado_price"], linestyle="dashdot", color="green", marker='o', label="Los Angeles")
ax1.plot(Miami_data_2015['Avg_avocado_price'], linestyle="dashdot", color="purple", marker='o', label="Miami/Ft. Lauderdale")  #Overlaying multiple line graphs within each subplot, where each graph displays the monthly average avocado prices in a single city
ax1.tick_params(labelbottom=False)

ax2=Plot_3.add_subplot(3,1,2)
ax2.plot(Boston_data_2016["Avg_avocado_price"], linestyle="dashdot", color="red", marker='o')
ax2.plot(Chicago_data_2016["Avg_avocado_price"], linestyle="dashdot", color="blue", marker='o')
ax2.plot(LA_data_2016["Avg_avocado_price"], linestyle="dashdot", color="green", marker='o')
ax2.plot(Miami_data_2016['Avg_avocado_price'], linestyle="dashdot", color="purple", marker='o') 
ax2.tick_params(labelbottom=False)

ax3=Plot_3.add_subplot(3,1,3)
ax3.plot(Boston_data_2017["Avg_avocado_price"], linestyle="dashdot", color="red", marker='o')
ax3.plot(Chicago_data_2017["Avg_avocado_price"], linestyle="dashdot", color="blue", marker='o')
ax3.plot(LA_data_2017["Avg_avocado_price"], linestyle="dashdot", color="green", marker='o')
ax3.plot(Miami_data_2017['Avg_avocado_price'], linestyle="dashdot", color="purple", marker='o')

Plot_3.suptitle("Monthly Average Avocado Prices by City: 2015(top), 2016(middle), 2017(bottom)") #Creating shared axis labels and title for all 3 plots
Plot_3.supxlabel("Month")
Plot_3.supylabel("Average avocado sale price ($)")

handles, labels= ax1.get_legend_handles_labels()
Plot_3.legend(handles, labels, loc="center left", bbox_to_anchor=(1.0, 0.5), title="City") #Creating a shared legend for all 3 plots

plt.tight_layout()
plt.show()


# Plot 4: Exploring Regional Preferences for Avocado Types: Analyze the preference for "conventional" vs. "organic" avocados in the top five cities with the highest total avocado sales. The figure should show the proportion of sales for each type of avocado in these cities over the three years.


#Chosen visualization: grouped and stacked bar graph, with year on the x axis, grouped by city, stacked by proportion of conventional and organic avocados sold (these will always add to 1)


#I already know from Plot 2 that Los Angeles, Phoenix/Tuscon, Portland, Dallas/Ft.Worth, and Plains have the highest total avocado sales among all the cities in the data


Avocados_top_5_cities=Avocados_data_filtered_cleaned.loc[Avocados_data_filtered_cleaned["region"].isin(["LosAngeles", "PhoenixTucson", "Portland", "DallasFtWorth", "Plains"])] 
Top_5_cities_2015=Avocados_top_5_cities.loc[Avocados_top_5_cities['Year'] == '2015']
Top_5_cities_2016=Avocados_top_5_cities.loc[Avocados_top_5_cities['Year'] == '2016']
Top_5_cities_2017=Avocados_top_5_cities.loc[Avocados_top_5_cities['Year'] == '2017'] #Dividing the data by year

Avocados_top_5_cities_conventional_2015=Top_5_cities_2015.loc[Top_5_cities_2015['type']=='conventional'].groupby("region").agg(Num_conventional_avocados=("Number_Avocados_Sold", "sum"))
Avocados_top_5_cities_organic_2015=Top_5_cities_2015.loc[Top_5_cities_2015['type']=='organic'].groupby("region").agg(Num_organic_avocados=("Number_Avocados_Sold", "sum"))

Avocados_top_5_cities_conventional_2016=Top_5_cities_2016.loc[Top_5_cities_2016['type']=='conventional'].groupby("region").agg(Num_conventional_avocados=("Number_Avocados_Sold", "sum"))
Avocados_top_5_cities_organic_2016=Top_5_cities_2016.loc[Top_5_cities_2016['type']=='organic'].groupby("region").agg(Num_organic_avocados=("Number_Avocados_Sold", "sum"))

Avocados_top_5_cities_conventional_2017=Top_5_cities_2017.loc[Top_5_cities_2017['type']=='conventional'].groupby("region").agg(Num_conventional_avocados=("Number_Avocados_Sold", "sum"))
Avocados_top_5_cities_organic_2017=Top_5_cities_2017.loc[Top_5_cities_2017['type']=='organic'].groupby("region").agg(Num_organic_avocados=("Number_Avocados_Sold", "sum")) #Aggregating the sum of conventional and organic avocados for each region within each year

Avocados_by_type_2015=pd.merge(Avocados_top_5_cities_conventional_2015, Avocados_top_5_cities_organic_2015, on="region") #Merging the conventional and organic avocado sales within each year
Avocados_by_type_2016=pd.merge(Avocados_top_5_cities_conventional_2016, Avocados_top_5_cities_organic_2016, on="region")
Avocados_by_type_2017=pd.merge(Avocados_top_5_cities_conventional_2017, Avocados_top_5_cities_organic_2017, on="region")

Avocados_by_type_2015['Proportion_conventional_2015']=Avocados_by_type_2015['Num_conventional_avocados']/(Avocados_by_type_2015['Num_conventional_avocados'] + Avocados_by_type_2015['Num_organic_avocados'])
Avocados_by_type_2015['Proportion_organic_2015']=Avocados_by_type_2015['Num_organic_avocados']/(Avocados_by_type_2015['Num_conventional_avocados'] + Avocados_by_type_2015['Num_organic_avocados'])
Avocados_by_type_2015['Year']='2015'

Avocados_by_type_2016['Proportion_conventional_2016']=Avocados_by_type_2016['Num_conventional_avocados']/(Avocados_by_type_2016['Num_conventional_avocados'] + Avocados_by_type_2016['Num_organic_avocados'])
Avocados_by_type_2016['Proportion_organic_2016']=Avocados_by_type_2016['Num_organic_avocados']/(Avocados_by_type_2016['Num_conventional_avocados'] + Avocados_by_type_2016['Num_organic_avocados'])
Avocados_by_type_2016['Year']='2016'

Avocados_by_type_2017['Proportion_conventional_2017']=Avocados_by_type_2017['Num_conventional_avocados']/(Avocados_by_type_2017['Num_conventional_avocados'] + Avocados_by_type_2017['Num_organic_avocados'])
Avocados_by_type_2017['Proportion_organic_2017']=Avocados_by_type_2017['Num_organic_avocados']/(Avocados_by_type_2017['Num_conventional_avocados'] + Avocados_by_type_2017['Num_organic_avocados']) #Calculating the proportions of conventional and organic avocados within each year and region
Avocados_by_type_2017['Year']='2017'

Plot_4_pivot_table=pd.concat([Avocados_by_type_2015, Avocados_by_type_2016, Avocados_by_type_2017]) #Vertically stacking the 2015, 2016, and 2017 aggregated dataframes
                             
Plot_4_pivot_table=Plot_4_pivot_table.reset_index().set_index(['Year', 'region'])
Plot_4_pivot_table=Plot_4_pivot_table[['Proportion_conventional', 'Proportion_organic']]

ax=Plot_4_pivot_table.plot.barh(rot=0, title="Proportion of conventional and organic avocado sales by year and region", stacked=True, color=['darkgreen', 'limegreen'])
ax.set_ylabel("Year and City")
ax.set_xlabel("Proportion of avocados sold")
ax.legend(loc="lower left", labels=['Conventional', 'Organic'])
plt.show()







