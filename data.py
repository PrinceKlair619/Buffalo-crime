#project part 2
import csv 
import json
import urllib.request

def list_dic_gen(v1,v2):
  dict={}
  list=[]
  acc = 0 
  for i in v2:
    for k in v1:
      dict[k]=i[acc]
      acc = acc + 1 
    list.append(dict)
    acc = 0 
    dict={}
  return list 

#print(list_dic_gen(['One','Two'], [['First','Second']]))
#print(list_dic_gen(['Second'], [['One'],['Third Fourth']]))

def read_values(file):
  with open(file) as f:
    reader = csv.reader(f)
    acc = 0 
    list = []
    list1 = []
    for i in reader:
      for q in i:
        list.append(q)
      if (acc!=0):
        list1.append(list)
      acc = 1
      list = []
  return list1

#print(read_values("pretend.csv"))

def list_gen(dic,key):
  list=[]
  list1=[]
  for i in dic:
    for y in key:
      for t in i.keys():
        if (t==y):
          list1.append(i[y])
    list.append(list1)
    list1=[]
  return list

#print(list_gen([{'Hint': 'Length 2 Not Required', 'Num' : 8675309},{'Num': 1, 'Hint' : 'Use 1st param order'}],['Hint', 'Num']))

def write_values(x,y):
  with open(y,"a") as f:
    writer=csv.writer(f)
    for i in x:
      writer.writerow(i)
      
#print(write_values([ ['2021','NY'] ], "pretend.csv"))
#print(write_values([['Something Meaninful'], ['Look a , comma']],"emp.csv"))

      
#project part 3 

def split_date(s):
  lst = []
  k = s[0]+s[1]+s[2]+s[3] 
  p = s[5]+s[6]
  lst.append(int(k))
  lst.append(int(p))
  return lst 

# print(split_date('2022-06-20T08:10:06.000'))

def fix_data(lod,k):
  for i in lod:
    j = split_date(i[k])
    i['year'] = j[0]
    i['month'] =j[1]
  return lod 

def json_loader(url):
  response = urllib.request.urlopen(url)
  content = response.read().decode()
  j = json.loads(content)
  return j

def make_values_numeric(lst,dict):
  for i in lst:
    for v in dict:
      if i==v:
        dict[i]=float(dict[i])
  return dict

# print(make_values_numeric(['number'],{'name' : 'ValJean', 'number' : '24601'}))

def save_data(lod,keys,filename):
  with open(filename,"w") as f:
    w=csv.writer(f)
    w.writerow(keys)
    for i in lod:
      lst = []
      for l in keys:
        lst.append(i[l])
      w.writerow(lst)

# dl = [{'date': '07-31-2021', 'location': 'NY', 'fake' : 'data'},
# {'location': 'NJ', 'date': '08-01-2021'}]

# #save_data(dl,['date', 'location'], 'bore.csv')

def load_data(file):
  lst = []
  with open(file) as f:
    r = csv.reader(f)
    k = next(r)
    for i in r:
      dict = {}
      for l in range(len(k)):
        dict[k[l]] = i[l]
      lst.append(dict)
  return lst

# print(load_data('sample.csv'))