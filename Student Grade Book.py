name={"darsh":100,"aahana":40,"hiral":20,"maulik":50,"pranshi":0}
total=0
for i in name.values():
    total=total+i
avg=total/len(name)
print("the class average is ",avg)
maximum=max(name.values())
minimum=min(name.values())
for k,v in name.items():
    if v==maximum:
        print("maximum value is ",maximum,"and the top scorer is ",k)
    elif v==minimum:
        print("minimum value is ",minimum,"and the bottom scorer is",k)
username=input("search the student's marks : ")
print("marks received by the students are",name.get(username,"student not found"))






