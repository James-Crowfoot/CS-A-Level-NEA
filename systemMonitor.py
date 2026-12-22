import psutil
from math import trunc
import sys
from colorama import Fore, Back, Style


def get_system_stats():
    os_platform = sys.platform # Windows: win32, linux: linux
    print("OS platform:", sys.platform)
    # Placeholder fallback values for if any fetching fails or temporary values
    cpu_usage = 00
    cpu_temp = 00 
    ram_usage = 0 
    ram_total = 0
    ram_percent = 0


    ram = psutil.virtual_memory()
    ram_percent = ram.percent
    print(ram.used)
    ram_usage = round(ram.used, 2) 
    ram_total = trunc(((ram.used / ram.percent)*100)/(10**9)) # calculate 1% of total ram and multiply by 100 to get a roughly the total ram
    ram_usage = round(ram_usage/(10**9),2) # convert to gigabytes
    cpu_usage = psutil.cpu_percent() ##ADD TO HTML


    if os_platform == "win32":
        print(Back.RED+Fore.BLACK+"Temperature not supported on windows servers.\nTemperature wil not be fetched."+Back.RESET,Fore.RESET)
    elif os_platform == "linux":
        ## get cpu temp
        print(Back.GREEN+Fore.BLACK+"Linux supported for temperatures.\nCpu: "+str(cpu_temp)+Back.RESET,Fore.RESET)

        temps = psutil.sensors_temperatures()
        cpu_temp = temps["cpu_thermal"][0][1]

        print(psutil.sensors_temperatures())

    #FInd CPU Temp method for windows?

    stats = {
        'cpu_temp': cpu_temp,
        'ram_usage': ram_usage,
        'ram_total': ram_total,
        'ram_percent': ram_percent,
    }
    return stats