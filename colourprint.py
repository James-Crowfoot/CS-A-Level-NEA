from colorama import Fore, Back, Style


def colprint(style,text): # Prints coloured text --> First letter is F or B for fore or back, then the colour, them B or D for bright or dim

    colourindex = 0
    styleindex = 0


    Fcodes = [Fore.RESET, Fore.RED,Fore.YELLOW,Fore.GREEN,Fore.CYAN,Fore.BLUE,Fore.MAGENTA,Fore.BLACK,Fore.WHITE]
    FLcodes = [Fore.RESET, Fore.LIGHTRED_EX,Fore.LIGHTYELLOW_EX,Fore.LIGHTGREEN_EX,Fore.LIGHTCYAN_EX,Fore.LIGHTBLUE_EX,
                   Fore.LIGHTMAGENTA_EX,Fore.LIGHTBLACK_EX,Fore.LIGHTWHITE_EX] #Foreground Light codes
    Cnames = ["RESET","red","yellow","green","cyan","blue","magenta","black","white"] # colour names
    Bcodes = [Back.RESET, Back.RED,Back.YELLOW,Back.GREEN,Back.CYAN,Back.BLUE,Back.MAGENTA,Back.BLACK,Back.WHITE] #background codes
    BLcodes = [Back.RESET, Back.LIGHTRED_EX,Back.LIGHTYELLOW_EX,Back.LIGHTGREEN_EX,Back.LIGHTCYAN_EX,Back.LIGHTBLUE_EX,
                       Back.LIGHTMAGENTA_EX,Back.LIGHTBLACK_EX,Back.LIGHTWHITE_EX] #Foreground Light codes
    Scodes = [Style.NORMAL,Style.DIM,Style.BRIGHT] #style codes

    location = style[0]
    colour = style[1:]

    print(colour[-1].upper() , colour[-1])
    if colour[-1].upper() == colour[-1]:
        print(colour[-1].upper() , colour[-1]) # the last character is uppercase
        if colour[-1] == "B": #Bright
            styleindex = 2
        elif colour[-1] == "D": #Dim
            styleindex = 1
        colour = colour[:-1]

    
    

    if colour[0] == "L":
        colour = colour[1:]
        #light colour
        if location == "F": #Fore
            colset = FLcodes
        elif location == "B": #Back
            colset = BLcodes
        else:
            print("colourprint error: Expecting F or B, got:",location)
    else:
        #regular
        if location == "F": #Fore
            colset = Fcodes
        elif location == "B": #Back
            colset = Bcodes
        else:
            print("colourprint error: Expecting F or B, got:",location)

    

    
    colourindex = 0
    for index in range(0,len(colset)-1):
        print(colour,Cnames[index])
        if colour == Cnames[index]:
            colourindex = index
            break
        else:
            colourindex = 0
    
    
    #print(location,colour)
    print(colset[colourindex]+Scodes[styleindex]+text+Fore.RESET+Style.NORMAL+Back.RESET)    
    
colprint("BLmagentaB","colourprint running")
