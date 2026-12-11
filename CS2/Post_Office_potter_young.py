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


    # Results
    pack_type = get_size(length, height, width)
    if pack_type == 'Unmailable':
        print('Unmailable')
        quit()

    zone1 = get_zone(zip1)
    zone2 = get_zone(zip2)
    if zone1 < 0 or zone2 < 0:
        print('Error with a zipcode number') # Failsafe, but it shouldn't be possible
        quit()
    if zone1 >= zone2:
        zone_diff = zone1 - zone2
    else:
        zone_diff = zone2 - zone1
    if zone_diff == 0:
        zone_diff = 1

    print(pack_type)
    print(determine_cost(pack_type, zone_diff))

def get_size(length, height, width):
    if (length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and width >= 0.007 and width <= 0.016):
        return 'Regular Post Card'
    
    elif (length >= 4.25 and length < 6 and height >= 6 and height < 11.5 and width >= 0.007 and width <= 0.015):
        return 'Large Post Card'
    
    elif (length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and width >= 0.016 and width < 0.25):
        return 'Envelope'

    elif (length >= 6.125 and length < 24 and height >= 11 and height <= 18 and width >= 0.25 and width <= 0.5):
        return 'Large Envelope'

    elif (length < 3.5 or height < 3.5 or width < 0.007):
        return 'Unmailable'

    elif (length > 24 or height > 18 or width > 0.5 and length + 2 * (height + width) <= 84):
        print(length + 2 * (height + width)) # temp
        return 'Package'

    elif (length > 24 or height > 18 or width > 0.5 and length + 2 * (height + width) > 84 and length + 2 *(height + width) <= 130):
        print(length + 2 * (height + width)) # temp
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

def determine_cost(package_type, zone_difference):
    if package_type == 'Regular Post Card':
        price = .2 + (.03 * zone_difference)
    elif package_type == 'Large Post Card':
        price = .37 + (.03 * zone_difference)
    elif package_type == 'Envelope':
        price = .37 + (.04 * zone_difference)
    elif package_type == 'Large Envelope':
        price = .6 + (.05 * zone_difference)
    elif package_type == 'Package':
        price = 2.95 + (.25 * zone_difference)
    elif package_type == 'Large Package':
        price = 3.95 + (.35 * zone_difference)
    else:
        price = 'Unmailable'

    return price

main()