import json
import csv

#用于解开嵌套的列表
def write_children(children, father_path):
    hand = []
    for i in children:
        full_path = f"{father_path}\\{i['name']}"
        hand.append([full_path, i["total_time"], i["self_time"]])
        grand_children = i.get("children")
        

        #判断是否存在children列表
        if isinstance(grand_children, list):
            hand += write_children(grand_children, full_path)
    return hand


json_path = r"C:\Users\admin\Downloads\func_data_summary.json"
save_path = r"D:\VScode\LearningSpace\reslut.csv"


#读取json
with open(json_path,"r") as f:
    data = json.load(f)


#写入csv
with open(save_path,"w") as f:
    writer = csv.writer(f)
    writer.writerow(['func','totaltime','selftime'])
    
    for i in data:
        fathername = i['name']
        writer.writerow([fathername, i['total_time'], i['self_time']])
        children = i.get('children')

        child_rows = write_children(children, fathername)
        writer.writerows(child_rows)