import csv
import bottle
import json
import process
import data

#bottle.route retrieves the info needed to run the program from the corresponding files

@bottle.route("/")
def index():
  return bottle.static_file("index.html",root=".")

@bottle.route("/index.js")
def frontend():
  return bottle.static_file("index.js",root=".")

@bottle.route("/ajax.js")
def ajax():
  return bottle.static_file("ajax.js",root=".")

#bottle.get are the paths for the ajax get request

@bottle.get("/BAR")
def BAR():
  dict={}
  lst=data.load_data("saved_data.csv")
  for i in lst:
    if i["year"] not in dict:
      dict[i["year"]]=0
    dict[i["year"]]+=1
  dict=process.remove_min(dict,20)
  return json.dumps(dict)

# all of these functions retrieve data and store it for other funtions to make the graphs 

@bottle.get("/PIE")
def PIE():
  dict={}
  lst=data.load_data("saved_data.csv")
  for i in lst:
    if i["day_of_week"] not in dict:
      dict[i["day_of_week"]]=0
    dict[i["day_of_week"]]+=1
  return json.dumps(dict)

#bottle.post gets the info and sends it back too 

@bottle.post("/Hour")
def accessData():
  data=json.loads(bottle.request.body.read().decode())
  return LINE(data)

def LINE(respond):
  dict={}
  user_input = respond["Input"]
  lst=data.load_data("saved_data.csv")
  for i in lst:
    if user_input == i["hour_of_day"]:
          if i["year"] not in dict:
            dict[i["year"]]=0
          dict[i["year"]]+=1
  return json.dumps(dict)

import os.path
def startup():
  csv_file = 'saved_data.csv'
  if not os.path.isfile(csv_file):
    url = 'https://data.buffalony.gov/resource/d6g9-xbgu.json?$limit=50000'
    info = data.json_loader(url)
    data.fix_data(info,"incident_datetime")
    heads = ['year','month','hour_of_day','incident_type_primary','day_of_week']
    data.save_data(info, heads, csv_file)

startup()
bottle.run(host="0.0.0.0",port=8080)
