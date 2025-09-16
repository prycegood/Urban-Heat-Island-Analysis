
import matplotlib.pyplot as plt
from pandas import *

# flight time for altitude
flight1_data = read_csv("FlightRecord_1_2.csv")
flight2_data = read_csv("FlightRecord_3_4.csv")
flight3_data = read_csv("FlightRecord_5.csv")

#import pdb;pdb.set_trace()

flight1_time = flight1_data['CUSTOM.updateTime [local]'].tolist()
flight2_time = flight2_data['CUSTOM.updateTime [local]'].tolist()
flight3_time = flight3_data['CUSTOM.updateTime [local]'].tolist()

flight1_alt = flight1_data['OSD.altitude [ft]'].tolist()
flight2_alt = flight2_data['OSD.altitude [ft]'].tolist()
flight3_alt = flight3_data['OSD.altitude [ft]'].tolist()

# flight time with temp and dew

sensor_data = read_csv("AirborneSensor_Data.csv")

sensor_time = sensor_data['FORMATTED DATE-TIME'].tolist()
sensor_temp = sensor_data['Temperature'].tolist()
sensor_dew = sensor_data['Dew Point'].tolist()

# graphing turf test of flight 1
# time start at 2:43 pm, time end at 2:55 pm

graph1_time = []
graph1_temp = []
graph1_dew = []
flag = False

for i in range(len(sensor_time)):
    if sensor_time[i] == ("10/2/2023 2:46:08 PM"):
        flag = True
    if flag:
        graph1_time.append(sensor_time[i])
        graph1_temp.append(sensor_temp[i])
        graph1_dew.append(sensor_dew[i])
    if sensor_time[i] == ("10/2/2023 2:55:28 PM"):
        break

# mapping to altitude

flag = False
graph1_alt = []
j = 0

for i in range(len(flight1_time)):
    if graph1_time[j][12:17] == flight1_time[i][2:7]:
        graph1_alt.append(flight1_alt[i])
        j += 1
    if j == len(graph1_time):
        break


#import pdb;pdb.set_trace()

plt.plot(graph1_temp, graph1_alt, marker="o")
plt.plot(graph1_dew, graph1_alt)
plt.legend()
plt.show()

#print(time[0])





