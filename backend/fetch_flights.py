import requests # https://pypi.org/project/requests/ # https://requests.readthedocs.io/en/latest/user/quickstart/
import sys

def clean_value(data, unit=""):
    if data is None:
        return "Not Currently Available"
    elif isinstance(data, str):
        return data.strip() 
    else:
        return f"{data}{unit}"

IRELAND_BOX = { # co-ordinates of bounding box around ireland #https://bboxfinder.com/#51.399206,-11.030273,55.441479,-5.295410
    "lamin":51.399206,
    "lomin":-11.030273,
    "lamax":55.441479,
    "lomax":-5.295410
}

TEST_BOX = { # test box to check none check works #https://bboxfinder.com/#-57.040730,112.500000,-56.267761,113.906250
    "lamin":-57.040730,
    "lomin":112.500000,
    "lamax":-56.267761,
    "lomax":113.906250
}

SEARCH_BOX = IRELAND_BOX

r = requests.get('https://opensky-network.org/api/states/all', params=SEARCH_BOX)
# https://opensky-network.org/api/states/all?lamin=51.399206&lomin=-11.030273&lamax=55.441479&lomax=-5.29541

if r.status_code != 200:
    print(f"OpenSky call failed Error {r.status_code} check url: {r.url}")
    sys.exit()

#print(r.url) 

opensky_dict = r.json() #extracting & storing OpenSky's json output to a dictionary

aircraft_states = opensky_dict['states'] #storing states(aircraft) list

if aircraft_states is None: 
    print("No aircraft found over Ireland")
    sys.exit()


for aircraft in aircraft_states:
    print("----------------------------------")
    print(f"{'Callsign:':<20} {clean_value(aircraft[1])}")
    print(f"{'Origin country:':<20} {clean_value(aircraft[2])}") 
    print(f"{'Latitude:':<20} {clean_value(aircraft[6])}")
    print(f"{'Longitude:':<20} {clean_value(aircraft[5])}")
    print(f"{'Barometric Altitude:' :<20} {clean_value(aircraft[7],'m')}") #barometric altitude chosen for now
    print(f"{'On-ground:':<20} {clean_value(aircraft[8])}") 


print("Number of Aircraft over Ireland: ", len(aircraft_states))