'''
Name: Potter Young
Description: A program determining the prices of packages
Bugs: None known
Date: -
Bonuses: -
Log: -
'''

def main():
    while True:
        data = input('Input data: ').split(', ')
        if len(data) > 5 or len(data) < 5:
            print('Something went wrong, please re-input the data (Error: Incorrect information formatting)\n')
            continue

        try:
            length = float(data[0])
        except ValueError:
            print('Something went wrong, please re-input the data (Error: Non-integer on length)\n')
            continue

        try:
            height = float(data[1])
        except ValueError:
            print('Something went wrong, please re-input the data (Error: Non-integer on height)\n')
            continue

        try:
            width = float(data[2])
        except ValueError:
            print('Something went wrong, please re-input the data (Error: Non-integer on width)\n')
            continue

        if len(list(data[3])) > 5 or len(list(data[3])) < 5:
            print('Something went wrong, please re-input the data (Error: Incorrect length on zipcode 1)\n')
            continue
        try:
            zip1 = int(data[3])
        except ValueError:
            print('Something went wrong, please re-input the data (Error: Non-integer on zipcode 1)\n')
            continue

        if len(list(data[4])) > 5 or len(list(data[4])) < 5:
            print('Something went wrong, please re-input the data (Error: Incorrect length on zipcode 2)\n')
            continue
        try:
            zip2 = int(data[4])
        except ValueError:
            print('Something went wrong, please re-input the data (Error: Non-integer on zipcode 2)\n')
            continue
        break

    pack_type = get_size(length, height, width)
    print(pack_type) # Temp
    zone1 = get_zone(zip1)
    zone2 = get_zone(zip2)
    print(zone1, zone2) # Temp
    if zone1 >= zone2:
        zone_tax = zone1 - zone2
    else:
        zone_tax = zone2 - zone1
    if zone_tax == 0:
        zone_tax = 1
    print(zone_tax) # Temp

def get_size(length, height, width):
    if (length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and width >= 0.007 and width <= .016):
        return 'Regular Post Card'
    
    elif (length > 4.25 and length < 6 and height > 6 and height < 11.5 and width >= 0.007 and width <= .015):
        return 'Large Post Card'
    
    elif (length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and width >= 0.016 and width <= .25):
        return 'Envelope'

    elif (length > 6.125 and length < 24 and height >= 11 and height <= 18 and width >= 0.25 and width <= .5):
        return 'Large Envelope'

    elif (length + width) * 2 <= 84:
        return 'Package'

    elif ((length + width) * 2 > 84 and (length + width) * 2 <= 130):
        return 'Large Package'
    
    else:
        return 'Unmailable'

def get_zone(zone):
    if (zone >= 1 and zone <= 6999):
        return 1
    elif (zone >= 7000 and zone <= 19999):
        return 2
    elif (zone >= 20000 and zone <= 35999):
        return 3
    elif (zone >= 36000 and zone <= 62999):
        return 4
    elif (zone >= 63000 and zone <= 84999):
        return 5
    elif (zone >= 85000 and zone <= 99999):
        return 6
    else:
        return -1

main()