import sys
import json

values_file = sys.argv[1]
tests_file = sys.argv[2]
report_file = sys.argv[3]

f = open(values_file, 'r', encoding='utf-8')
values_data = json.load(f)
f.close()

value_dict = {}
if type(values_data) == list:
    for item in values_data:
        value_dict[item['id']] = item['value']
else:
    for item in values_data['values']:
        value_dict[item['id']] = item['value']

f = open(tests_file, 'r', encoding='utf-8')
tests_data = json.load(f)
f.close()

def fill_values(obj):
    if type(obj) == dict:
        if 'id' in obj and obj['id'] in value_dict:
            obj['value'] = value_dict[obj['id']]
        for key in obj:
            fill_values(obj[key])
    elif type(obj) == list:
        for item in obj:
            fill_values(item)

fill_values(tests_data)

f = open(report_file, 'w', encoding='utf-8')
json.dump(tests_data, f, indent=2, ensure_ascii=False)
f.close()