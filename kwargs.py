#kwargs
'''def Details(**a):
    print(a)
    print(type(a))
Details()
d={"idno":[10,20,30,40],
   "names":["bhanu","monali","rekha"],
   "status":["p","a","p"]
   }
Details(**d)'''
'''def Details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
Details()
d={"idno":[10,20,30],
   "names":["bhanu","monali","rekha"],
   "status":["p","a","p"]
    }
Details(**d)'''
'''def Task(*a,**b):
    print(a)
    print(type(a))
    for i in b.items():
     print(b)
d={"name":"harsha",
   "qualification":"b.tech"
    }
e=[10,20,30,40]
Task(*e,**d)'''
#max() min() sum()
'''print(max(3,4,5,6,7,8,9))
print(min(1,2,3,4,5,6,7,8,9,10))
a=1,2,3,4,5,6,7,8,9,10
print(sum(a))'''
#marks analysis report
b=[]
while True:
   a=int(input("enter total number of students"))
   for i in range(1,a+1):
     s=int(input(f"enter s{i} marks"))
     b.append(s)
   print("marks analysis report............")
   print("total students",a)
   print(max(b))
   print(min(b))
   print(sum(b))
   print(sum(b)/a)
   
    
       
      
    
       
        




