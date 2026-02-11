# def fn1(num):
#     l1=[num]
#     while num != 1:
#         if num%2 == 0:
#             num = num//2
#             l1.append(num) 
#         else:
#             num = 3*num+1
#             l1.append(num) 
#     return l1
#     pass

# # a = fn1(5)
# # print(a)


# def fn2(oct_num):
#     dec_num = 0
#     power = 0
#     while oct_num > 0:
#         x = oct_num%10
#         y = 8**power*x
#         power += 1
#         dec_num += y
#         oct_num = oct_num//10
#     return dec_num

# # b = fn2(100)
# # print(b)


# def fn3(num):
#     num = abs(num)
#     if num < 100:
#         return False
#     while num >= 100:
#         r = num % 10
#         m = (num // 10) % 10
#         l = (num // 100) % 10
#         if l == r:
#             return True
    
#         num = num // 10
#     return False
#     pass

# # c = fn3(-1016)
# # print("RUDRAKSH IS GAY:", c)


# def fn4(num_1, num_2):

#     def removefn(num):
#         final_num = 0
#         prev_digit = None
#         tens_place = 1
#         while num > 0:
#             last_digit = num % 10
#             if last_digit != prev_digit:
#                 final_num = final_num + last_digit * tens_place
#                 prev_digit = last_digit
#                 tens_place *= 10
#             num //= 10
#         return final_num

#     num_1 = removefn(num_1)
#     num_2 = removefn(num_2)       
#     if num_1 == num_2:
#         return True
#     else:
#         return False
    
# # d = fn4(13313, 133313)
# # print(d)


# def fn5(txt):
#     freq_dict = {}
#     for char in txt:
#         char = char.lower()
#         if char.isalpha():
#             if char in freq_dict:
#                 freq_dict[char] += 1
#             else:
#                 freq_dict[char] = 1
#     return freq_dict
#     pass

# # e1 = fn5('mama')
# # e2 = fn5('hiihihih123')
# # print(e1)
# # print(e2)



# def fn7(d, bonus, year):
#     d[year] = {}
#     for prev_year in d.keys():
#         if prev_year == year - 1:
#             for employee_name, employee_details in d[prev_year].items():
#                 new_salary = employee_details[2] + bonus
#                 d[year][employee_name] = [employee_details[0], employee_details[1], new_salary]
#     return d
#     pass

# # records = {
# # 2020:{"John":["Managing Director","Full-time",65000],
# #       "Sally":["HR Director","Full-time",60000],
# #       "Max":["Sales Associate","Part-time",20000]}, 
# # 2021:{"John":["Managing Director","Full-time",70000],
# #       "Sally":["HR Director","Full-time",65000],
# #       "Max":["Sales Associate","Part-time",25000]}
# #       }

# # g = fn7(records,7500,2022)
# # print(g)


# def fn8(d, key , value):
#     for new_key in d:  
#         if new_key == key:
#             d[new_key] = [d[new_key], value]
#     if key not in d:
#         d[key] = value
#     pass

# # my_dict = {"Alice": "Engineer"}
# # h = fn8(my_dict, "Alice", "Manager")
# # print(h)


# def fn9(d):
#     new_dict = {}
#     for eid, edata in d.items():
#         department = edata.get('department')
#         info = {'emp_id': eid, 'name': edata.get('name'), 'position': edata.get('position')} 
#         if department not in new_dict:
#                 new_dict[department] = []
#         new_dict[department].append(info)
    
#     return new_dict

# # employees = {
# # 1: {'name': 'John Doe', 'position': 'Manager', 'department': 'Sales'},
# # 2: {'name': 'Sara Miller', 'position': 'Budget Advisor', 'department': 'Finance'},
# # 3: {'name': 'Jane Smith', 'position': 'Engineer', 'department': 'Engineering'},
# # 4: {'name': 'Bob Johnson', 'position': 'Analyst', 'department': 'Finance'},
# # 5: {'name': 'Clark Wayne', 'position': 'Senior Developer', 'department': 'Engineering'}
# # }
# # i = fn9(employees)
# # print(i)

#     with open(file_name, 'r') as f: 
#         contents = f.read() 
#         words = contents.split
#         words.insert(0, ".")
    
#         lst = []
#         outputs = {}
    
#         for i in (words):
#             if "," in i:
#                 temp = i.split(",")
#                 temp.insert(1, ",")
#                 lst.extend(temp)

#             elif "." in i:
#                 temp = i.split(".")
#                 temp.insert(1, ".")
#                 lst.extend(temp)

#             elif "!" in i:
#                 temp = i.split("!")
#                 temp.insert(1, "!")
#                 lst.extend(temp)

#             if not k:
#                 lst.append(i)
    
#         for i in lst:
#             if not i:
#                 lst.remove(i)
    
#         for i in range(len(lst)): 
#             if i < len(lst) - 1:
#                 if lst not in outputs.keys():
#                     outputs.update({lst[i]:[]})
#                 if lst[i+1] not in outputs[lst[i]]:
#                     outputs[lst[i].append(lst[i+1])]
#     return outputs


# lst_1 = [32, 15]
# lst_2 = [11, 44]

# print(lst_1.append(lst_2))

box = None
temp = None
for i in range(4) :
    if i % 3 != 0 :
        temp = Node(i)
        temp.next = box
        box = temp