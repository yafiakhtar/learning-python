import pickle
while True:
    print('''
         1.Add record
         2.Display record
         3.search record
         4.Exit
         ''')
          
    ch=int(input("Enter your choice:"))
    l=[]
    if ch==1:
        f=open("student.dat","ab")
        Admn=int(input("Enter the value:"))
        name=input("Enter the name:")
        percentage=int(input("Enter the percentage:"))
        r=[Admn,name,percentage]
        pickle.dump(r,f)
        print("record added ")
        f.close()
    elif ch==2:
        f=open("student.dat","rb")
        while True:
            try:
                dt=pickle.load(f)
                print(dt)
            except EOFError:
                break
        f.close()
    elif ch==3:
        si=int(input("Enter the percentage No:"))
        f=open("student.dat","rb")
        fl=False
        while True:
            try:
                dt=pickle.load(f)
                for i in dt:
                    if i==si:
                        fl=True
                        print("Record Found...")
                        print("admn:",dt[0])
                        print("Name:",dt[1])
                        print("percentage:",dt[2])
            except EOFError:
                break
            if fl==False:
                print("Record not found...")
        f.close()
    elif ch==4:
         break
    else:
        print("invalid")

#-------------------------------------------------------------------------------------------#

import pickle
while True:
    print('''
         1.Add record
         2.Display record
         3.search record
         4.Exit
         ''')
          
    ch=int(input("Enter your choice:"))
    l=[]
    if ch==1:                                   #add
        f=open("book.dat","ab")
        b_no=int(input("Enter the book No:"))
        b_name=input("Enter the book name:")
        author=input("Enter author:")
        r=[b_no,b_name,author]
        pickle.dump(r,f)
        print("record added ")
        f.close()
        
    elif ch==2:                                 #display
        f=open("book.dat","rb")
        while True:
            try:
                dt=pickle.load(f)
                print(dt)
            except EOFError:
                break
        f.close()
    elif ch==3:                                 #search
        si=int(input("Enter the book author:"))
        f=open("book.dat","rb")
        fl=False
        while True:
            try:
                dt=pickle.load(f)
                for i in dt:
                    if i==si:
                        fl=True
                        print("Record Found...")
                        print("book No:",dt[0])
                        print("book Name:",dt[1])
                        print("author name:",dt[2])
            except EOFError:
                break
            if fl==False:
                print("Record not found...")
        f.close()
    elif ch==4:                                 #exit
         break
    else:
        print("invalid")