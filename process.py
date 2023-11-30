def gen_dictionary(data,key):
  acc={}
  for i in data:
    if key in i :
      v = i[key]
      acc[v] = 0 
  return acc

def total_matches(lod,k,v):
  sum = 0 
  for i in lod:
    if i[k]== v:
      sum = sum + 1
  return sum 
  
def total_matches_specific(lod,k,v,k2,v2):
  acc = 0 
  for i in lod:
    if i[k] == v and i[k2]== v2:
      acc = acc + 1
  return float(acc) 

def remove_min(data,val):
  new_dic = {}
  for i in data.keys():
    if data[i] > val: 
      new_dic[i] = data[i]
  return new_dic
      
# data = [{"case_number":"22-1710216","incident_datetime":"2022-06-20T08:10:06.000","incident_type_primary":"LARCENY/THEFT","incident_description":"Buffalo Police are investigating this report of a crime.It is important to note that this is very preliminary information and further investigation as to the facts and circumstances of this report may be necessary.","parent_incident_type":"Theft","hour_of_day":"8","day_of_week":"Monday","address_1":"100 Block N PARADE AV","city":"Buffalo","state":"NY","created_at":"2022-06- 20T08:10:06.000"} ,{"case_number":"22-1790230","incident_datetime":"2022-06- 27T14:40:00.000","incident_type_primary":"LARCENY/THEFT","incident_description":"Buffalo Police are investigating this report of a crime.It is important to note that this is very preliminary information andfurther investigation as to the facts and circumstances of this report may be necessary.","parent_incident_type":"Theft","hour_of_day":"8","day_of_w eek":"Tuesday","address_1":"300 Block DEARBORN ST","city":"Buffalo","state":"NY","location":{"type":"Point","coordina tes":[-78.903,42.939]},"latitude":"42.939","longitude":"- 78.903","created_at":"2022-06- 28T08:49:00.000","census_tract_2010":"59","census_block_group_2010":"3 ","census_block_2010":"3007","census_tract":"59","census_block":"3005" ,"census_block_group":"3","neighborhood_1":"Black Rock","police_district":"District D","council_district":"NORTH","tractce20":"005900","geoid20_tract":"36 029005900","geoid20_blockgroup":"360290059003","geoid20_block":"360290 059003005",":@computed_region_kwzn_pe6v":"10",":@computed_region_eziv_ p4ck":"72",":@computed_region_uh5x_q5mi":"50",":@computed_region_dwzh_ dtk5":"147",":@computed_region_xbxg_7ifr":"9",":@computed_region_tmcg_ v66k":"1",":@computed_region_fk4y_hpmh":"5",":@computed_region_ff6v_jb aa":"88",":@computed_region_h7a8_iwt4":"10",":@computed_region_vsen_jb mg":"2"} ,{"case_number":"22-1800242","incident_datetime":"2022-06- 28T23:30:00.000","incident_type_primary":"ASSAULT","incident_descripti on":"Buffalo Police are investigating this report of a crime. It is important to note that this is very preliminary information and further investigation as to the facts and circumstances of this report may be necessary.","parent_incident_type":"Assault","hour_of_day":"9","day_of _week":"Wednesday","address_1":"19TH ST & DELAWARE AV","city":"Buffalo","state":"NY","created_at":"2022-06- 29T09:50:00.000"}]

# sampleData = [{'experience': 100, 'chaos': 19, 'unhappy': 21, 'genuine': 20, 'muscle': 1}, {'bruh': 10, 'chaos': 19, 'crazy': 210, 'dude': 340, 'unhappy': 21}]

# sample = {'experience': 37, 'chaos': 19, 'unhappy': 21, 'genuine': 20, 'muscle': 90}

# print(gen_dictionary(data, 'hour_of_day'))
# print(total_matches(data, 'hour_of_day', '8'))
# print(total_matches_specific(sampleData, 'chaos' , 19 , 'unhappy' , 21))
# print(remove_min(sample, 20))
