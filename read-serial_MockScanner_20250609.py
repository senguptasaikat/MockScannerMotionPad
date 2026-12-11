import serial
from datetime import datetime
import sys
import matplotlib.pyplot as plt
import numpy as np
import time
import pdb

arduino_port = "/dev/cu.usbmodem"+ sys.argv[1]

# baud rate is bits/s. 115200 represents 115.2 bits/ms
# 16 channels with 8 bits/channel = 128 bits/reading
# Equals 0.89 readings/ms or 1.113 ms/reading.

baud = 9600
fileName = sys.argv[2]

samples = 100000 #how many samples to collect
data_win = 500 # how many samples to display in the window

plt.ion()  # Enable interactive mode
fig = plt.figure()
ax = fig.add_subplot(111)
plt.ylim(0,1000)
plt.xlim([0,data_win])


lines = []
num_lines = 12


# Initialize lines with empty data
for _ in range(num_lines):
    line, = ax.plot([], [])
    lines.append(line)


ax.set_xlabel('Time (ms)')
ax.set_ylabel('Data')
ax.set_title('Real Time Data')
ax.legend(['Data'],loc='upper right')


# Continuously update and plot data
x_data = []
y_data = [[] for _ in range(num_lines)]


ser = serial.Serial(arduino_port, baud)
print("Connected to Arduino port:" + arduino_port)
file = open(fileName, "w")
print("Created File")

line = 0 #start at 0 because our header is 0 (not real data)

print_labels = False

while line <= samples:
    
    asciiData = str(ser.readline().decode('ascii'))
    getData = str(asciiData)
    
    #getData=str(ser.readline(), 'windows-1252')
    data=getData[0:][:-2]
    data = data
    dt = datetime.now()
    data = data + dt.strftime("%Y/%m/%d, %H:%M:%S.%f")
    print(data)

    file.write(data + "\n") #write data with a newline
    
    tmp = asciiData.split()
    intData = [int(i) for i in tmp if i.isnumeric()]
    #print(intData)
    
    x_data.append([line+1])
    
    for j in range(num_lines):
        y_data[j].append(intData[j])
       
    if len(x_data) > data_win:
    	x_data = x_data[-data_win:]  	       
    	tmp = np.transpose(y_data)
    	tmp = tmp[-data_win:][:] 
    	tmp_trans = np.transpose(tmp)	
    	y_data = tmp_trans.tolist()
    	    
    for k in range(num_lines):
        lines[k].set_xdata(x_data)
        lines[k].set_ydata(y_data[k])
    
    plt.draw()
    plt.pause(0.010)
    
    if line > data_win:
      plt.xlim([line-data_win, line+1])
      ax.set_xticks(np.arange(line-data_win, line+1, data_win/5))
        
    line = line+1
    
    
print("Data collection complete!")
file.close()