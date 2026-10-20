import requests # https://pypi.org/project/requests/ # https://requests.readthedocs.io/en/latest/user/quickstart/

IRELAND_BOX = { # co-ordinates of bounding box around ireland #https://bboxfinder.com/#51.399206,-11.030273,55.441479,-5.295410
    "lamin":51.399206,
    "lomin":-11.030273,
    "lamax":55.441479,
    "lomax":-5.295410
}
r = requests.get('https://opensky-network.org/api/states/all',params=IRELAND_BOX)
# https://opensky-network.org/api/states/all?lamin=51.399206&lomin=-11.030273&lamax=55.441479&lomax=-5.29541
print(r.url) 